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

# model_ranking: no `--upgrade-deps` (it fetched the newest pip, unhashed, before the hash-checked install).
$(VENV)/pyvenv.cfg:
	$(SYS_PY) -m venv $(VENV)

# model_ranking (D-177): from the hash-checked locks, so a tree runs the versions the suite was run on; then the
# project itself, with nothing more resolved or fetched. `make lock` (stack.mk) rewrites them. venv_owner.py
# refuses a venv another work tree owns (#264).
$(VENV)/.installed: pyproject.toml requirements/dev.lock requirements/build.lock | $(VENV)/pyvenv.cfg
	@$(SYS_PY) scripts/venv_owner.py $(VENV)
	$(PIP) install --require-hashes -r requirements/dev.lock -r requirements/build.lock
	$(PIP) install --no-deps --no-build-isolation -e .
	@touch $@

# The venv wherever a pyproject.toml is, on any stack: another stack's stack.mk may run its legs with $(PY).
install: $(if $(or $(ON_PYTHON),$(wildcard pyproject.toml)),$(VENV)/.installed)  ## the venv and the project's dependencies; writes .gp/installed
	@$(SYS_PY) scripts/venv_owner.py $(VENV)
	@$(SYS_PY) scripts/write_install_marker.py

lint: install  ## ruff over src, tests and scripts (another stack: STACK_LINT)
	$(if $(ON_PYTHON),$(PY) -m ruff check src tests scripts,$(if $(strip $(STACK_LINT)),$(STACK_LINT),$(call skip,lint)))

format: install  ## black, then ruff --fix
	$(PY) -m black src tests
	$(PY) -m ruff check --fix src tests

typecheck: install  ## mypy over src (another stack: STACK_TYPECHECK)
	$(if $(ON_PYTHON),$(PY) -m mypy src,$(if $(strip $(STACK_TYPECHECK)),$(STACK_TYPECHECK),$(call skip,typecheck)))

# model_ranking: in parallel, with the served artifact required, and offline at the OS level on macOS (#122,
# OFFLINE_RUN in stack.mk); then the per-module coverage floor over the coverage.json this run wrote (W-041).
test: install  ## the test suite (another stack: STACK_TEST)
	$(if $(ON_PYTHON),MODEL_RANKING_REQUIRE_ARTIFACT=1 $(OFFLINE_RUN) $(PY) -m pytest -n auto,$(call bound,STACK_TEST))
	$(if $(ON_PYTHON),$(PY) -B scripts/module_coverage_floor.py)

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

# model_ranking (D-177, INV-80): every hash-checked lock, extras included, the versions that install; no lock
# fails closed, since an audit of nothing would pass.
LOCKS := $(sort $(wildcard requirements/*.lock))

deps: install  ## the declared dependencies against known advisories (CI runs it on every PR; another stack: STACK_DEPS)
	@test -n "$(LOCKS)" || { echo "FAIL [deps]: no lock under requirements/ -- the audit would read nothing"; exit 1; }
	$(if $(ON_PYTHON),$(PY) -m pip_audit --strict --disable-pip $(addprefix -r ,$(LOCKS)),$(if $(strip $(STACK_DEPS)),$(STACK_DEPS),$(call skip,deps)))

# model_ranking: the repo's own artifact and a build stamp from HEAD unless set (the engine refuses to start
# without them), on loopback only.
run: install  ## serve the app locally with reload (uvicorn on port 8080)
	MODEL_RANKING_DB="$${MODEL_RANKING_DB:-$(CURDIR)/advisor.db}" \
	APP_BUILD="$${APP_BUILD:-dev-$$(git rev-parse --short HEAD 2>/dev/null || echo unknown)}" \
	$(PY) -m uvicorn app.adapter.main:app --host 127.0.0.1 --port 8080 --reload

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

# ---- model_ranking's own targets (moved from the v7 Makefile by the v8.0 upgrade). They live here, not in
# stack.mk, because docs/prd.md and docs/security-invariants.md cite them and their tests read this file.

# `make check` also runs the iOS client's two legs (D-207 clause 3): the Engine layer's Swift suite and the
# privacy invariant against resolved declarations. A prerequisite list without a recipe adds to v8's `check:`.
check: swift-test client-decls

.PHONY: lock coverage-floor swift-test swift-test-parallel client-decls ui-test model-tier cold-start journey smoke-deps

#: #122: the operating system this runs on; `make -n test UNAME_S=Darwin` shows the macOS recipe anywhere.
#: `:=`, not `?=`: a variable in the environment must not turn the offline run off (the W3 review's M6);
#: only the command line names the system.
UNAME_S := $(shell uname -s)
OFFLINE_RUN = $(if $(filter Darwin,$(UNAME_S)),MODEL_RANKING_REQUIRE_OFFLINE=1 /usr/bin/sandbox-exec -f scripts/offline.sb,)

lock: install  ## rewrite requirements/*.lock from pyproject.toml (needs the network; #35, D-177)
	$(PY) scripts/lock_dependencies.py

coverage-floor: install  ## W-041: no module carries materially less test proof than the rest (make test runs it)
	$(PY) -B scripts/module_coverage_floor.py

#: D-150 clause 1 as amended: the Swift count floor is the number of lines in the committed test manifest, and
#: the manifest is compared name by name with the tests the toolchain discovers, so a deleted test is seen.
SWIFT_TEST_MANIFEST := ios/EngineTests/test-manifest.txt
#: #179: on macOS every `swift test` runs inside the same offline profile as `make test`, from `ios/`,
#: so a child the Swift suite starts is offline too (the tripwire sees this process's sessions only).
#: SwiftPM's own sandbox cannot nest inside it, so it is off (`--disable-sandbox`, measured by the
#: M19-W3 review); the suite still runs nothing but the Engine's sources.
#: R1 (the M21-W4 review): each `swift test` runs under `scripts/watchdog.py`, which kills it (SIGKILL) and
#: fails past this many seconds, so a hang fails the leg instead of stalling it.
SWIFT_TEST_LIMIT ?= 1800
SWIFT_WATCHDOG = $(SYS_PY) -B ../scripts/watchdog.py $(SWIFT_TEST_LIMIT)
SWIFT_TEST = $(if $(filter Darwin,$(UNAME_S)),MODEL_RANKING_REQUIRE_OFFLINE=1 $(SWIFT_WATCHDOG) /usr/bin/sandbox-exec -f ../scripts/offline.sb swift test --disable-sandbox,$(SWIFT_WATCHDOG) swift test)
#: #181: the deadline tests again on a one-thread cooperative pool, after the whole suite. A call that
#: blocks a thread in the router's race then holds the only thread, so the router is late while the
#: tests' control timer, on a dispatch queue, is not. A filter that matched nothing would exit 0, so
#: the count must be the manifest's.
SWIFT_STRICT_POOL_RUN = want=`grep -c '\.SlowTierTests/' $(SWIFT_TEST_MANIFEST)`; \
	out=`cd ios && LIBDISPATCH_COOPERATIVE_POOL_STRICT=1 $(SWIFT_TEST) --filter 'SlowTierTests/' 2>&1`; rc=$$?; \
	echo "$$out" > build/swift-test-strict-pool.log; \
	got=`echo "$$out" | grep -E "Executed [0-9]+ tests, with" | tail -1 | sed -E 's/.*Executed ([0-9]+) tests.*/\1/'`; \
	if [ $$rc -ne 0 ] || [ "$$got" != "$$want" ]; then \
		echo "$$out" | grep -E "error:|failed \(" | head -30; \
		echo "swift-test FAIL: SlowTierTests on a one-thread pool ran $${got:-0} of $$want, or failed (\#181; build/swift-test-strict-pool.log)"; \
		exit 1; \
	fi; \
	echo "swift-test PASS: SlowTierTests on a one-thread pool, $$got of $$want (\#181)"
SWIFT_TEST_FLOOR := $(shell grep -c . $(SWIFT_TEST_MANIFEST))

swift-test: ## W-038: run the Engine layer's Swift tests against the SHIPPING sources
	@# In `check:` so it runs without being remembered; SKIPPED, loudly, where there is no toolchain. No pipe: a
	@# pipe once handed make `tail`'s status. A count floor and the manifest: `swift test` exits 0 having run nothing.
	@if command -v swift > /dev/null 2>&1; then \
		out=`cd ios && $(SWIFT_TEST) 2>&1`; rc=$$?; mkdir -p build; echo "$$out" > build/swift-test.log; [ $$rc -eq 0 ] || { echo "$$out" | grep -E "error:|failed \(" | head -30; echo "(full swift output: build/swift-test.log)"; exit 1; }; \
		line=`echo "$$out" | grep -E "Executed [0-9]+ tests, with" | tail -1`; \
		if echo "$$line" | grep -q "skipped"; then \
			echo "swift-test FAIL: a test was SKIPPED, which counts as executed."; \
			echo "$$line"; \
			echo "  M16-W1 review, M-3: a skipped test left the count and the manifest intact."; \
			exit 1; \
		fi; \
		n=`echo "$$line" | sed -E 's/.*Executed ([0-9]+) tests.*/\1/'`; \
		if [ -z "$$n" ] || [ "$$n" -lt $(SWIFT_TEST_FLOOR) ]; then \
			echo "swift-test FAIL: ran $${n:-0} test(s), floor is $(SWIFT_TEST_FLOOR)."; \
			echo "  A suite that stops being discovered exits 0 and reports nothing."; \
			exit 1; \
		fi; \
		( cd ios && $(SWIFT_TEST) --list-tests 2>/dev/null ) | LC_ALL=C sort > build/swift-tests-discovered.txt; \
		if ! diff -u $(SWIFT_TEST_MANIFEST) build/swift-tests-discovered.txt > build/swift-manifest.diff 2>&1; then \
			echo "swift-test FAIL: the discovered tests are not the manifest (D-150)."; \
			head -20 build/swift-manifest.diff; \
			echo "  A test deleted from the code but left here, or added and not listed, stops the gate."; \
			echo "  Regenerate deliberately: cd ios && swift test --list-tests | LC_ALL=C sort > EngineTests/test-manifest.txt"; \
			exit 1; \
		fi; \
		echo "swift-test PASS: $$n test(s), each one named in $(SWIFT_TEST_MANIFEST)"; \
		$(SWIFT_STRICT_POOL_RUN); \
	else \
		echo "swift-test SKIPPED NO-ENVIRONMENT: no swift toolchain on PATH"; \
	fi

swift-test-parallel:  ## the Swift suite with --parallel, judged from xUnit (faster by hand than swift-test)
	@# `swift test --parallel` prints no `Executed N tests` line, and a serial run writes no xUnit
	@# report, so this leg reads the report: failures, skips, and EXACTLY the manifest's tests
	@# (scripts/swift_xunit_gate.py). The report is removed first so a stale one cannot pass.
	@# A skip is read from the SOURCES: measured, `--parallel` reports a skipped test as passed.
	@if command -v swift > /dev/null 2>&1; then \
		mkdir -p build; rm -f build/swift-xunit.xml; \
		out=`cd ios && $(SWIFT_TEST) --parallel --xunit-output ../build/swift-xunit.xml 2>&1`; rc=$$?; \
		echo "$$out" > build/swift-test-parallel.log; \
		[ $$rc -eq 0 ] || { echo "$$out" | grep -E "error:|failed|✘" | head -30; echo "(full swift output: build/swift-test-parallel.log)"; exit 1; }; \
		$(SYS_PY) -B scripts/swift_xunit_gate.py build/swift-xunit.xml $(SWIFT_TEST_MANIFEST) $(dir $(SWIFT_TEST_MANIFEST)) || exit 1; \
		$(SWIFT_STRICT_POOL_RUN); \
	else \
		echo "swift-test SKIPPED NO-ENVIRONMENT: no swift toolchain on PATH"; \
	fi

client-decls: install  ## W-122 / D-126: the privacy invariant checked against RESOLVED declarations
	@# Six rounds of a word list over the client were each bypassed by the next seat -- backticks,
	@# a comment between two tokens, a typealias, `NSMutableURLRequest`, a markdown link, Handoff.
	@# This type-checks the client against the iOS SDK and reads what the COMPILER bound each
	@# reference to, where all of those are the same declaration. On a Mac without Xcode it fails
	@# (#175); on another host it says SKIPPED.
	$(PY) -B scripts/client_decl_gate.py

ui-test: install  ## D-175: the iOS UI tests on the simulator, against a local engine (not in check, gate or CI)
	@bash scripts/ui_test.sh

model-tier:  ## #351: how well Apple Intelligence reads the golden set and m24, beside the wording tier (needs the model)
	@$(PY) scripts/model_tier.py $(MODEL_TIER_ARGS)

# The release's checks against the DEPLOYED engine (`/going-live`): each runs the project's script under docs/.
cold-start:  ## boot against ZERO persisted state, via the deployment's real mechanism
	@test -f docs/cold-start.sh || { \
	  echo "FAIL [cold-start]: docs/cold-start.sh does not exist."; \
	  echo "  This gate says the artefact boots from nothing -- fresh volume, fresh container, the"; \
	  echo "  REAL image, not a repo-local approximation. Nothing is wired, so that claim is false."; \
	  echo "  binds: name the artefact the deployment actually consumes."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@bash docs/cold-start.sh

journey:  ## one recorded walkthrough at human speed against the DEPLOYED url (URL=...)
	@test -n "$(URL)" || { \
	  echo "FAIL [journey]: no URL. Usage: make journey URL=https://<deployed>"; \
	  echo "  This gate binds to the DEPLOYED artefact. A journey against localhost is a different"; \
	  echo "  claim about a different object -- that is the NOT-BINDING finding, not a pass."; \
	  exit 1; }
	@test -f docs/journey.sh || { \
	  echo "FAIL [journey]: docs/journey.sh does not exist."; \
	  echo "  Cold entry, credential lifecycle, a paying-customer round trip asserting CONTENT, and"; \
	  echo "  one cross-feature sequence. ~60 lines and one URL, for the best catch ratio we have."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@URL="$(URL)" bash docs/journey.sh

smoke-deps:  ## invoke EACH external dependency for real and inspect the RESULT
	@test -f docs/smoke-deps.sh || { \
	  echo "FAIL [smoke-deps]: docs/smoke-deps.sh does not exist."; \
	  echo "  This gate says every external dependency was invoked for real and its RESULT inspected."; \
	  echo "  Nothing is wired, so that claim is currently false and this build is red on purpose."; \
	  echo "  Write one real call per dependency (model / queue / store / callback), then re-run."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@bash docs/smoke-deps.sh


# INV-80's second half, kept through the DevFlow v8.0 upgrade (D-266, as amended): every DECLARED dependency exists
# on PyPI and its first release is 90 days old or more. It reads the network, so it is not a leg of the offline
# `make gate`; CI's install-and-governance job runs it on every pull request.
.PHONY: slopsquat
slopsquat:  ## declared dependencies exist on PyPI and are not brand new (offline = non-zero, never clean)
	$(PY) -B scripts/slopsquat_check.py
