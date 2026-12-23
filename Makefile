# The one place the build, test, lint and gate commands live. `make help` lists every target.
#
# DevFlow v8.0 keeps three speeds apart on purpose:
#   check-fast  -- after every edit (the post-edit hook): lint on the changed files only, seconds
#   gate        -- once before a push (the pre-push hook): lint, types, tests, secrets
#   CI          -- every pull request: the same, plus the dependency audit
# Nothing slower than check-fast ever runs after an edit.

# A Python >= 3.11: the first of these that runs, is new enough and can build a venv (Debian's system
# Python without python3-venv cannot). Override with `make install PYTHON=/path/to/python`.
PYTHON ?= $(shell \
  for v in python3.13 python3.12 python3.11 python3 python; do \
    if command -v $$v >/dev/null 2>&1; then \
      if $$v -c "import sys, ensurepip, venv; sys.exit(0 if sys.version_info >= (3,11) else 1)" 2>/dev/null; then \
        echo $$v; break; \
      fi; \
    fi; \
  done)
PYTHON := $(PYTHON)
SYS_PY = $(or $(PYTHON),$(error no Python >= 3.11 found on PATH -- install one (INSTALL.md) or pass PYTHON=/path/to/python))
export PYTHONUTF8 := 1

VENV ?= .venv
VENV_BIN := $(if $(wildcard $(VENV)/Scripts/python.exe),$(VENV)/Scripts,$(if $(wildcard $(VENV)/bin/python),$(VENV)/bin,$(if $(filter Windows_NT,$(OS)),$(VENV)/Scripts,$(VENV)/bin)))
PY := $(VENV_BIN)/python
PIP := $(PY) -m pip

# The product's stack: the one word in `.devflow-stack` (`python` when absent). On any other stack the project
# binds its own commands in `stack.mk`: STACK_LINT, STACK_TYPECHECK, STACK_TEST, STACK_FAST (the post-edit lint),
# STACK_DEPS. An unbound leg says so and is skipped -- except STACK_TEST, which the gate cannot do without.
STACK := $(firstword $(shell cat .devflow-stack 2>/dev/null | tr -d '\r') python)
ON_PYTHON := $(filter python,$(STACK))
-include stack.mk
skip = @echo "$(1): not bound for stack '$(STACK)' -- skipped (bind it in stack.mk, INSTALL.md)"
bound = $(if $(strip $($(1))),$($(1)),@echo "BIND ME: $(1) is not set for stack '$(STACK)' -- define it in stack.mk (INSTALL.md)" >&2; exit 1)

.DEFAULT_GOAL := help
.PHONY: help install test lint format typecheck check check-fast gate secrets deps run clean standup hooks labels next-adr prune-merged leak-scan cost cost-advise export-project conformance

help:  ## this list
	@grep -hE '^[a-zA-Z0-9_.-]+:[^#]*## ' $(MAKEFILE_LIST) | sort \
	  | sed -E 's/^([a-zA-Z0-9_.-]+):[^#]*## /\1|/' | awk -F'|' '{printf "  %-16s %s\n", $$1, $$2}'

$(VENV)/pyvenv.cfg:
	$(SYS_PY) -m venv --upgrade-deps $(VENV)

$(VENV)/.installed: pyproject.toml | $(VENV)/pyvenv.cfg
	$(PIP) install -e ".[dev]"
	@touch $@

# The venv wherever a pyproject.toml is, on any stack: another stack's stack.mk may run its legs with $(PY).
install: $(if $(or $(ON_PYTHON),$(wildcard pyproject.toml)),$(VENV)/.installed)  ## the venv and the project's dependencies; writes .gp/installed
	@$(SYS_PY) scripts/write_install_marker.py

lint: install  ## ruff over src and tests (another stack: STACK_LINT)
	$(if $(ON_PYTHON),$(PY) -m ruff check src tests,$(if $(strip $(STACK_LINT)),$(STACK_LINT),$(call skip,lint)))

format: install  ## black, then ruff --fix
	$(PY) -m black src tests
	$(PY) -m ruff check --fix src tests

typecheck: install  ## mypy over src (another stack: STACK_TYPECHECK)
	$(if $(ON_PYTHON),$(PY) -m mypy src,$(if $(strip $(STACK_TYPECHECK)),$(STACK_TYPECHECK),$(call skip,typecheck)))

test: install  ## the test suite (another stack: STACK_TEST)
	$(if $(ON_PYTHON),$(PY) -m pytest,$(call bound,STACK_TEST))

check: lint typecheck test  ## lint, types and tests, offline

# The post-edit hook's target. Lint on the files changed since HEAD (and new ones), nothing else: the tests run
# at the push. Never the suite here -- three field projects lost 1-8 minutes on every edit to that.
check-fast:  ## after an edit: lint on the changed files only (another stack: STACK_FAST)
ifeq ($(ON_PYTHON),python)
	@f=$$( { git diff --name-only --diff-filter=d HEAD -- '*.py'; git ls-files -o --exclude-standard -- '*.py'; } 2>/dev/null | sort -u); \
	if [ -z "$$f" ]; then echo "check-fast: no changed Python file"; \
	elif [ -x "$(PY)" ] || [ -f "$(PY).exe" ]; then $(PY) -m ruff check $$f; \
	else echo "check-fast: no venv yet -- run make install"; fi
else
	$(if $(strip $(STACK_FAST)),$(STACK_FAST),$(call skip,check-fast))
endif

gate: check secrets  ## once before a push: lint, types, tests, secrets (the pre-push hook runs it)
	@echo "gate PASS"

secrets:  ## gitleaks over the files git tracks, every match redacted
	@$(SYS_PY) scripts/secrets_scan.py

deps: install  ## the declared dependencies against known advisories (CI runs it on every PR; another stack: STACK_DEPS)
	$(if $(ON_PYTHON),$(PY) -m pip_audit --strict .,$(if $(strip $(STACK_DEPS)),$(STACK_DEPS),$(call skip,deps)))

run: install  ## serve the app locally with reload (uvicorn on port 8080)
	$(PY) -m uvicorn app.adapter.main:app --host 0.0.0.0 --port 8080 --reload

clean:  ## remove the venv and every tool cache
	rm -rf $(VENV) .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage
	find . -type d -name __pycache__ -exec rm -rf {} +

standup:  ## where things stand in one screen: open PRs, open issues, later.md, git state
	@bash scripts/standup.sh

hooks:  ## once per clone: git runs .githooks/pre-push (make gate) before every push
	@git config core.hooksPath .githooks && echo "core.hooksPath = .githooks -- pre-push now runs make gate"

labels:  ## once per repo: create the issue labels on GitHub (only the missing ones)
	@$(SYS_PY) scripts/create_labels.py

next-adr:  ## the next free ADR id in docs/decisions.md
	@$(SYS_PY) scripts/next_adr.py

prune-merged:  ## delete local branches whose work is on the default branch (PR=<n> also that PR's branch); local only
	@$(SYS_PY) scripts/prune_merged.py $(if $(PR),--pr $(PR))

leak-scan:  ## REPORT ONLY: tracked files that look like data (a dump, a key store, a large CSV); always exits 0
	@$(SYS_PY) scripts/leak_scan.py

cost:  ## tokens this project's Claude Code sessions spent, from their transcripts (FROM=<date|sha> TO=.. DIR=..)
	@$(SYS_PY) scripts/cost_ledger.py $(if $(FROM),--from "$(FROM)") $(if $(TO),--to "$(TO)") $(if $(DIR),--dir "$(DIR)")

cost-advise:  ## three token rules over the same transcripts: context bloat, subagents on the top tier, unpaid cache writes
	@$(SYS_PY) scripts/cost_ledger.py --advise $(if $(FROM),--from "$(FROM)") $(if $(TO),--to "$(TO)") $(if $(DIR),--dir "$(DIR)")

# Distribution only: neither the exporter nor the conformance suite ships into a project.
export-project:  ## produce an installation from this package (DEST=/path; distribution only)
	@test -n "$(DEST)" || { echo "usage: make export-project DEST=/path/to/your-project"; exit 2; }
	@test -f scripts/export_project.py || { echo "export-project: this is an installation, not the package"; exit 2; }
	@$(SYS_PY) scripts/export_project.py "$(DEST)"

conformance:  ## the package's own tests (distribution only)
	@test -d conformance || { echo "conformance: this is an installation, not the package -- nothing to run"; exit 0; }
	@$(SYS_PY) conformance/run-all.py
