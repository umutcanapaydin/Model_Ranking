# The single source of truth for build, test, lint and gate commands. Use these targets; do not
# invent ad-hoc shell pipelines. `make help` lists every one of them.

# Auto-detect a Python >= 3.11: the first of these names that runs and is new enough. Override
# with `make install PYTHON=/path/to/python`. Seed C.2: pin a minimum, not a fixed version.
# `python` is last for Windows, where the python.org installer names it so, and where `python3`
# can be the Microsoft Store alias -- it prints an error and exits non-zero, so the version test
# skips it rather than choosing it. A candidate must also be able to build a venv: Debian and
# Ubuntu ship a system Python without `ensurepip` (python3-venv is a separate package), and on the
# first CI run in a python:3.12 container the system python3.13 came first and `make install`
# failed there. Such a Python is skipped, not chosen.
PYTHON ?= $(shell \
  for v in python3.13 python3.12 python3.11 python3 python; do \
    if command -v $$v >/dev/null 2>&1; then \
      if $$v -c "import sys, ensurepip, venv; sys.exit(0 if sys.version_info >= (3,11) else 1)" 2>/dev/null; then \
        echo $$v; break; \
      fi; \
    fi; \
  done)
# Searched once, not at every use.
PYTHON := $(PYTHON)

# The interpreter for DevFlow's own scripts. They need only the standard library, so they run
# before `make install` too: the one found above, else the venv's (built with PYTHON=...). None at
# all stops the recipe with the reason, rather than running a script through whatever `python3`
# happens to mean on this machine.
SYS_PY = $(or $(PYTHON),$(firstword $(wildcard $(PY) $(PY).exe)),$(error no Python >= 3.11 found on PATH -- install one (INSTALL.md) or pass PYTHON=/path/to/python))

# Every Python this Makefile starts reads and writes UTF-8, whatever the console's code page: on a
# cp1254 (Turkish) Windows console, a file written in the locale encoding and read back as UTF-8
# lost its letters, and a script printing an arrow crashed after its work was done.
export PYTHONUTF8 := 1

VENV ?= .venv
# A Windows venv keeps its interpreter in Scripts/, every other OS in bin/. Read from the venv once
# it exists; before that -- the first `make install` -- from the OS.
VENV_BIN := $(if $(wildcard $(VENV)/Scripts/python.exe),$(VENV)/Scripts,$(if $(wildcard $(VENV)/bin/python),$(VENV)/bin,$(if $(filter Windows_NT,$(OS)),$(VENV)/Scripts,$(VENV)/bin)))
PY := $(VENV_BIN)/python
PIP := $(PY) -m pip

# The product's stack: the one word in `.devflow-stack`, which `/setup-project` writes (`python`
# when the file is absent). On `python`, lint, typecheck, test and deps run as written below. On any
# other stack they run the commands the project binds in its own `stack.mk` -- STACK_LINT,
# STACK_TYPECHECK, STACK_TEST, STACK_DEPS (INSTALL.md, binding another stack) -- and a leg nobody
# bound FAILS with `BIND ME:`: a gate that goes green over a stack it cannot see is the claim nobody
# checks. DevFlow's own tooling (the venv, check_records, conformance, slopsquat, the pip-audit of
# pyproject.toml) stays Python on every stack.
STACK := $(firstword $(shell cat .devflow-stack 2>/dev/null | tr -d '\r') python)
ON_PYTHON := $(filter python,$(STACK))
# `make check`, the offline half of the gate: DevFlow's record checks first, the code legs last, and above
# `stack.mk` on purpose -- make runs `check:`'s prerequisites in the order it reads them, so a project's own
# come after these. `make gate` runs the conformance suite before the first code leg (below): a records or
# docs refusal costs seconds, not the tests' minutes (#51).
# model_ranking keeps its own legs (D-207 clause 3): `closes` stays out of `make check` (D-161, D-199), and
# conformance, swift-test and client-decls are in it; in v7.3's order, the records first (#51).
check: session-check check-records check-records-selftest install-check harvest-context-check shell-dialect wave-check-all conformance lint typecheck test swift-test client-decls  ## the offline half of the gate, one leg after another (the post-edit hook runs check-fast)
-include stack.mk
# `make check-fast` only (scripts/check_fast.py), both empty unless `stack.mk` or this file sets them:
# CHECK_FAST_OWN_LEGS -- `check:` prerequisites that each get a leg of their own, beside the code legs;
# CHECK_FAST_FORMS -- `target=form` pairs: check-fast runs `form` in place of `target`
# (`swift-test=swift-test-parallel`). `make check` never uses a form. INSTALL.md has the example.
CHECK_FAST_OWN_LEGS ?=
CHECK_FAST_FORMS ?=
ifneq ($(filter gate,$(MAKECMDGOALS)),)
lint typecheck test $(CHECK_FAST_OWN_LEGS): | conformance
endif
# $(call bound,VAR): the project's command for VAR, or a failure naming what to bind, and where.
bound = $(if $(strip $($(1))),$($(1)),@echo "BIND ME: $(1) is not set for stack '$(STACK)' -- define it in stack.mk (INSTALL.md: binding another stack)" >&2; exit 1)
# $(call need,TOOL,WHAT): stop with exit 2 -- cannot run, not a finding -- when TOOL is not on PATH.
need = @command -v $(1) >/dev/null 2>&1 || { echo "$(1) not installed: cannot $(2) (INSTALL.md)" >&2; exit 2; }

.DEFAULT_GOAL := help

# Every target is declared phony. `conformance` is also a directory: undeclared, make called the
# target "up to date" and never ran it, so `make gate` skipped the whole conformance suite.
.PHONY: help ui-test install lock test lint format typecheck check check-fast check-red check-docs check-edit check-commit swift-build-tests pytest-collect check-fast-config ci-liveness gate falsify conformance shell-dialect secrets deps slopsquat run clean standup bootstrap-check cold-start journey smoke-deps closes closure-check wave-check export-project labels hooks install-check check-records check-records-selftest coverage-floor swift-test swift-test-parallel client-decls wave-check-all harvest-context harvest-context-check run-check session-check mode review-need closing-keywords deploy-check guard-pin ci-diff gate-ok next-adr review-need-branch model-tier findings-check prune-merged owner-bundle doctor cost cost-advise leak-scan

help:  ## this list, generated from the annotation on each target (a hand-written list drifts)
	@grep -hE '^[a-zA-Z0-9_.-]+:[^#]*## ' $(MAKEFILE_LIST) | sort \
	  | sed -E 's/^([a-zA-Z0-9_.-]+):[^#]*## /\1|/' | awk -F'|' '{printf "  %-24s %s\n", $$1, $$2}'

# The venv is built only when it is missing (`pyvenv.cfg` exists in every venv, on every OS), and
# the editable install runs only when pyproject.toml changed since the last one. A phony
# prerequisite here once kept the venv permanently out of date: every target rebuilt it over the
# network, and an offline `make check` failed on pip rather than on anything it checks.
# No `--upgrade-deps` (the M18 closure security seat's S5): it fetched the newest pip, unhashed, and
# ran it before the hash-checked install. The Python's bundled pip installs the locks, pip among them.
$(VENV)/pyvenv.cfg:
	@echo "Using Python: $$($(SYS_PY) --version) at $$(command -v $(SYS_PY))"
	$(SYS_PY) -m venv $(VENV)

# M18-W6 (#35, D-177): from the locks, so a working tree runs the versions the suite was run on and
# builds with a locked setuptools; then the project itself, with nothing more resolved or fetched.
# `make lock` rewrites the locks after a pyproject change.
$(VENV)/.installed: pyproject.toml requirements/dev.lock requirements/build.lock | $(VENV)/pyvenv.cfg
	@$(SYS_PY) scripts/venv_owner.py $(VENV)
	$(PIP) install --require-hashes -r requirements/dev.lock -r requirements/build.lock
	$(PIP) install --no-deps --no-build-isolation -e .
	@touch $@

lock: install  ## rewrite requirements/*.lock from pyproject.toml (needs the network; #35)
	$(PY) scripts/lock_dependencies.py

install: $(VENV)/.installed  ## Stage 0: create the venv, install the project, write .gp/installed
# The marker records the version this tree installed, derived from the records' own
# `process_version`. It fails closed: a version nobody can establish is what it exists to prevent.
# #264 (round 2's R1): the venv is checked on every install, not only when pip runs, since `make test`
# installs first and a venv another tree owns runs that tree's code.
	@$(SYS_PY) scripts/venv_owner.py $(VENV)
	@$(PY) scripts/write_install_marker.py

#: #122: the operating system this runs on; `make -n test UNAME_S=Darwin` shows the macOS recipe anywhere.
#: `:=`, not `?=`: a variable in the environment must not turn the offline run off (the W3 review's M6);
#: only the command line names the system.
UNAME_S := $(shell uname -s)
OFFLINE_RUN = $(if $(filter Darwin,$(UNAME_S)),MODEL_RANKING_REQUIRE_OFFLINE=1 /usr/bin/sandbox-exec -f scripts/offline.sb,)

test: install  ## pytest in parallel, with the served artifact required, offline on macOS (another stack: STACK_TEST)
	@# `-n auto`: one worker per core (8 on the owner's Mac). Measured before adopting it: three
	@# parallel runs, 908 passed each time, and coverage.json identical to a serial run (3188
	@# lines, 89%) -- the coverage floor below reads that file, so a parallel run that lost
	@# coverage data would have turned the floor into a false alarm. CI runs `pytest -n auto` too
	@# since #424 (py3.12 took 16 minutes serially). A single test by hand: plain `pytest path`.
	@# #122 (option B): on macOS the run is offline at the OS level, children included
	@# (`scripts/offline.sb`), and says it must be: the suite refuses to start if a child could still
	@# reach the network. No sandbox-exec on a Mac is a failure here, never an unguarded run.
	$(if $(ON_PYTHON),MODEL_RANKING_REQUIRE_ARTIFACT=1 $(OFFLINE_RUN) $(PY) -m pytest -n auto,$(call bound,STACK_TEST))
	@# W-041's per-module floor reads the coverage.json this run just wrote, so it runs HERE, in the
	@# same recipe: under DevFlow v6.6's check-fast a separate `coverage-floor` prerequisite would run
	@# in another leg, beside the tests, and read the previous run's file (D-161).
	$(if $(ON_PYTHON),$(PY) -B scripts/module_coverage_floor.py)
	@# #137: CI skips what this machine runs (the built advisor.db, Xcode, macOS), so its skip budget
	@# was seen only after a push. The count CI will skip, from the tests' `needs` markers, must be the
	@# budget, here, before one.
	$(if $(ON_PYTHON),$(PY) -B scripts/coverage_floor.py --derive)

lint: install  ## ruff over src, tests and scripts (another stack: STACK_LINT)
	$(if $(ON_PYTHON),$(PY) -m ruff check src tests scripts,$(call bound,STACK_LINT))

format: install  ## black, then ruff --fix, over src and tests
	$(PY) -m black src tests
	$(PY) -m ruff check --fix src tests

typecheck: install  ## mypy (strict) over src (another stack: STACK_TYPECHECK)
	$(if $(ON_PYTHON),$(PY) -m mypy src,$(call bound,STACK_TYPECHECK))

coverage-floor: install  ## W-041: no module carries materially less test proof than the rest
	@# W-041. The per-module half of the coverage gate; the global floor lives in pyproject.
	@# `make test` runs it after pytest; this target is for running it by hand on the last run.
	$(PY) -B scripts/module_coverage_floor.py

#: D-150 clause 1 as amended (W-111). The floor is no longer typed: it is the number of lines in
#: the committed test manifest, and the manifest is compared NAME BY NAME with the tests the
#: toolchain discovers. A typed integer could not see a deleted test -- the count and the
#: declarations drop together -- and it had been wrong three times. Deleting a test now requires
#: deleting its line here, which a reviewer sees in the diff.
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
	@# A test nobody types is a test that does not run -- W-032, this project's own finding, which
	@# is why this is in `check:` and not a thing you remember. SKIPPED rather than failed where
	@# there is no toolchain: a gate that fails on a machine without Xcode gets switched off, and
	@# the skip is loud so it cannot be mistaken for a pass.
	@# NO PIPE. `swift test | tail -3` was written here first and `make swift-test` returned 0 with
	@# a deliberately broken assertion -- the pipe hands make `tail`'s status, and the failure did
	@# not even appear in the three lines shown. A gate that cannot fail, shipped inside the wave
	@# whose whole subject is code nothing executes. Proven broken, then fixed, then proven again.
	@# A COUNT FLOOR, because `swift test` exits 0 having executed nothing. Measured: a package
	@# whose test target contains no cases prints `Executed 0 tests, with 0 failures` and returns 0,
	@# so a target excluded by a bad `path:`, or a suite that stops being discovered, would pass this
	@# gate in silence. That is the THIRD time in this one wave that a Swift gate could not fail --
	@# first a pipe swallowing the status, then `runner` calling commands that do not exist, now
	@# this. Same shape as `coverage-floor`: the floor is raised deliberately, never lowered quietly.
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

check-fast: install  ## `make check`'s legs side by side -- what the post-edit hook runs; `make check` stays the merge gate
	@$(PY) scripts/check_fast.py --make "$(MAKE)" $(CHECK_FAST_ARGS)

# The owner's ruling of 2026-10-10 on commit-after-check-fast, as the M21 closure applies it: the gates the
# commit-msg hook runs (scripts/commit_gate.py) besides check-fast.
check-red: install  ## a declared red test commit's gate: check-fast without the legs that run tests, with the builds
	@$(PY) scripts/check_fast.py --make "$(MAKE)" --without test swift-test conformance client-decls --with swift-build-tests pytest-collect

check-docs: install  ## a docs-only commit's gate: check-fast without the Swift tests and the compiled gate, which read no Markdown
	@$(PY) scripts/check_fast.py --make "$(MAKE)" --without swift-test client-decls

# D-264 (#660, the owner's speed ruling of 2026-12-14): the post-edit hook's check and a code commit's gate. `make gate`
# before every push and CI still run everything.
check-edit: install  ## the post-edit hook's check (D-264): a document runs the record checks, any other file lint and types
	@if [ "$(CHECK_FAST_ARGS)" = "--only-records" ]; then $(PY) scripts/check_fast.py --make "$(MAKE)" --only-records; \
	else $(MAKE) --no-print-directory -o install lint typecheck && echo "check-edit PASS: lint and types (the tests run at the commit, everything at the push)"; fi

check-commit: install  ## a code commit's gate (D-264): check-fast without the test and Swift legs, then the tests the staged files reach (CHECK_COMMIT_PATHS_FILE: the hooks' list) and the security-invariant tests; check-fast when they cannot be mapped
	@set -f; sel=`$(PY) -B scripts/changed_tests.py $${CHECK_COMMIT_PATHS_FILE:+--paths-file "$$CHECK_COMMIT_PATHS_FILE"}`; rc=$$?; \
	if [ $$rc -ne 0 ] || [ "$$sel" = ALL ]; then echo "check-commit: running the whole of check-fast"; $(PY) scripts/check_fast.py --make "$(MAKE)"; \
	else $(PY) scripts/check_fast.py --make "$(MAKE)" --without test swift-test client-decls || exit 1; \
	if [ -n "$$sel" ]; then MODEL_RANKING_REQUIRE_ARTIFACT=1 $(OFFLINE_RUN) $(PY) -m pytest -q -n auto --no-cov -p no:cacheprovider $$sel || exit 1; fi; \
	echo "check-commit PASS: check-fast without the test and Swift legs, and the tests the staged files reach"; fi

#: check-red's builds (the fixes review's round 2, M1): a red commit's tests fail by design, so none runs, but
#: its code and its tests must still compile and collect. `swift build --build-tests` runs as `swift test` does
#: (offline on macOS, under the watchdog) and skips where swift-test skips.
SWIFT_BUILD_TESTS = $(if $(filter Darwin,$(UNAME_S)),MODEL_RANKING_REQUIRE_OFFLINE=1 $(SWIFT_WATCHDOG) /usr/bin/sandbox-exec -f ../scripts/offline.sb swift build --build-tests --disable-sandbox,$(SWIFT_WATCHDOG) swift build --build-tests)

swift-build-tests:  ## check-red's Swift leg: the Engine package and its tests compile; no test runs
	@if command -v swift > /dev/null 2>&1; then \
		mkdir -p build; out=`cd ios && $(SWIFT_BUILD_TESTS) 2>&1`; rc=$$?; echo "$$out" > build/swift-build-tests.log; \
		[ $$rc -eq 0 ] || { echo "$$out" | grep -E "error:" | head -30; echo "swift-build-tests FAIL (full swift output: build/swift-build-tests.log)"; exit 1; }; \
		echo "swift-build-tests PASS: the Swift package and its tests compile"; \
	else \
		echo "swift-build-tests SKIPPED NO-ENVIRONMENT: no swift toolchain on PATH"; \
	fi

pytest-collect: install  ## check-red's Python leg: every test module imports and is collected; no test runs
	$(if $(ON_PYTHON),$(OFFLINE_RUN) $(PY) -m pytest --collect-only -q -p no:cacheprovider -o addopts="-ra --strict-markers --strict-config",@echo "pytest-collect SKIPPED NO-ENVIRONMENT: the stack is not python")

swift-test-parallel:  ## `swift-test` for `check-fast`: the same suite with --parallel, judged from xUnit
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

wave-check-all: install  ## every wave-close record validated, not only the one you name
	@# W-032 / this project's own field finding: a gate that is not in the command people type
	@# does not run. The wave-record validator failed all four of one milestone's records on the
	@# same three lines and nobody knew until someone ran it by hand at closure.
	$(PY) -B scripts/wave_check_all.py

harvest-context:  ## v5.2 (16-2): regenerate the control roster a field harvest grades GP against
	@$(SYS_PY) scripts/gen_harvest_context.py

# What check_fast.py reads: exactly these two lines. Asking make, not parsing stack.mk, reads a value
# wherever it was set -- stack.mk, this file, the command line.
check-fast-config:  ## the two check-fast settings, CHECK_FAST_OWN_LEGS and CHECK_FAST_FORMS, as make sees them
	@echo "own: $(strip $(CHECK_FAST_OWN_LEGS))"
	@echo "forms: $(strip $(CHECK_FAST_FORMS))"

# ADVISORY, and deliberately not reachable from `gate`: it asks GitHub about runs that already
# happened, so it can say CI has stopped starting (a billing or runner limit) but cannot stop a push.
# It always exits 0. `make doctor` (its `ci` line, for /start-session) and bootstrap-check C12 report it.
ci-diff:  ## ADVISORY: what DevFlow changed in its workflows from the version this tree came from to the one it runs, and the owner's one command (make ci-diff [FROM=<tag>] [TO=<tag>])
	@$(SYS_PY) scripts/ci_diff.py $(if $(FROM),--from $(FROM)) $(if $(TO),--to $(TO))

ci-liveness:  ## ADVISORY, never a gate leg: did the latest CI runs start any step? (gh; always exits 0)
	@$(SYS_PY) scripts/ci_liveness.py

# REPORT ONLY (owner ruling, 2026-10-28), never a gate leg, always exit 0: /setup-project runs it once on an adopted codebase.
leak-scan:  ## REPORT ONLY: tracked files that look like data -- a database, a dump, a key store, a file over 256 KB, a CSV or JSON naming personal fields (always exits 0)
# ci: none -- report only; the adoption audit records its lines, and no gate reads them
	@$(SYS_PY) scripts/leak_scan.py

# Read-only and never a gate leg: /start-session's checks in one call (v7.3). `make check-fast` stays its own step.
doctor:  ## where this session stands, one line per check by stable id (session environment mode run deploy ci prs settings claude-code): pass, warn or fail; JSON=1 prints JSON
# ci: none -- it reads this machine and this Claude Code session, which CI has neither of
	@$(SYS_PY) scripts/doctor.py $(if $(JSON),--json)

# ADVISORY, never a gate leg, tokens never USD (owner ruling): the transcripts are on this machine only.
cost:  ## ADVISORY: tokens this project's Claude Code sessions spent, from their transcripts -- the `Cost:` line (make cost [FROM=<date|sha>] [TO=..] [DIR=<projects dir>])
# ci: none -- the transcripts it reads are on the developer's machine, not in CI
	@$(SYS_PY) scripts/cost_ledger.py $(if $(FROM),--from "$(FROM)") $(if $(TO),--to "$(TO)") $(if $(DIR),--dir "$(DIR)")

cost-advise:  ## ADVISORY: three token rules over the same transcripts -- context bloat, subagents on the top tier, 1-hour cache writes that never paid back
# ci: none -- the transcripts it reads are on the developer's machine, not in CI
	@$(SYS_PY) scripts/cost_ledger.py --advise $(if $(FROM),--from "$(FROM)") $(if $(TO),--to "$(TO)") $(if $(DIR),--dir "$(DIR)")

# `gate` is the ONE name that means "everything this pipeline claims to enforce". The pre-push hook
# and `/pre-merge` run it, the post-edit hook runs its offline half (`make check-fast`), and CI runs
# the same legs step by step. A control that is not reachable from here is not claimed anywhere.
gate: check conformance falsify secrets deps slopsquat  ## THE gate -- everything the documents claim, actually wired
	@echo "gate PASS: $^"
	@$(SYS_PY) scripts/gate_stamp.py write $(MAKEFILE_LIST)

gate-ok:  ## PASS while HEAD is the commit `make gate` last passed on and the tree is clean (pre-push, /pre-merge)
	@$(SYS_PY) scripts/gate_stamp.py check $(SHAS)

harvest-context-check:  ## v5.2 (16-2): fail if HARVEST-CONTEXT.md is stale against the controls
# Distribution-side, like `falsify`. An installation has no roster to keep current and no
# `falsifications.py` to derive one from, so it SAYS so rather than failing on a file it never had.
	@if [ -f .gp-distribution ]; then $(SYS_PY) scripts/gen_harvest_context.py --check; else \
	  echo "harvest-context SKIPPED: this is an installation, not the distribution package."; fi
falsify:  ## break every control on purpose; one that cannot be broken is not a control (distribution only)
# In an installation there is no `.gp-distribution` and no falsification registry, so this SAYS it
# skipped rather than failing on a file the project never had. It is never silent: silence is how a
# leg leaves a gate unnoticed.
# ci: none -- an installation has no registry to break; DevFlow's own repository runs it in its CI
	@if [ -f .gp-distribution ]; then $(SYS_PY) conformance/falsify.py; else \
	  echo "falsify SKIPPED: this is an installation, not the distribution package."; \
	  echo "  The falsification registry proves the pipeline's own controls before a package ships."; \
	  echo "  Your project does not maintain them, so there is nothing here to falsify."; fi

# The venv's interpreter when there is one (the workflow check needs its PyYAML), else the one
# found above. Decided when the recipe runs: a venv built earlier in the same `make gate` counts.
conformance:  ## every gate proven against inputs it must reject
	@if [ -f "$(PY)" ] || [ -f "$(PY).exe" ]; then $(PY) conformance/run-all.py; \
	  else $(SYS_PY) conformance/run-all.py; fi

shell-dialect:  ## every shipped .sh parses and declares one dialect
	$(call need,bash,check the shell scripts)
	@bash scripts/shell_dialect_check.sh

mode:  ## this project's working mode, light or heavy (docs/project-brief.md `Working mode:`; unset: heavy)
	@$(SYS_PY) scripts/brief_fields.py mode

model-tier:  ## #351: how well Apple Intelligence reads the golden set and m24, beside the wording tier (needs the model)
# ci: none -- CI has no Apple Intelligence; the probe exits 2 NOT RUNNABLE where the model is not available
	@$(PY) scripts/model_tier.py $(MODEL_TIER_ARGS)

next-adr:  ## the next free ADR ids (D- and P-) in docs/decisions.md -- /log-decision asks this instead of reading the file
# ci: none -- a number for the session writing an ADR; CI writes none
	@$(SYS_PY) scripts/next_adr.py

review-need:  ## which review a change needs: none, code-reviewer, security, or both (make review-need [RANGE=A..B])
	@$(SYS_PY) scripts/review_need.py $(if $(RANGE),--range $(RANGE))

# #255 (D-206 clause 6): GitHub closes an issue that a closing keyword precedes in a commit message once the
# commit reaches the default branch, whatever the PR body says, and `closingIssuesReferences` reads only the
# body. Advisory, NOT a leg of `check`: exit 1 when the range would close any issue, 2 when no range is given
# or it is empty or unreadable -- never a pass. `/pre-merge` asks it.
closing-keywords:  ## which issues the commit messages in a range would close on merge; advisory, not in check (make closing-keywords RANGE=A..B)
	@$(SYS_PY) scripts/closing_keywords.py $(if $(RANGE),--range $(RANGE))
review-need-branch:  ## review-need over this branch since it left the default branch -- no argument, so the allow list matches it exactly
	@$(SYS_PY) scripts/review_need.py

# /pre-merge's two questions of the PR itself (v7.3): every finding id of a fix's or an enhancement's verdicts is a
# row of the PR body's findings table (A26), and no commit message closes an issue the PR does not (A29, #255).
findings-check:  ## every finding id (B/M/K/R) of this branch's fix or enhancement verdicts has a row in the PR body's findings table (make findings-check [RANGE=A..B] [PR=<n>])
# ci: none -- it reads the pull request's body through gh, and CI grades no pull request's body
	@$(SYS_PY) scripts/pr_check.py findings $(if $(RANGE),--range $(RANGE)) $(if $(PR),--pr $(PR))

# v7.3's `closing-keywords` (scripts/pr_check.py, against the PR's own closing issues) is not taken: model_ranking's
# target above (#255, D-206 clause 6) answers the same question for any closing keyword in the range, PR or not.

# /post-merge (#50): GitHub deletes a merged PR's branch (`delete_branch_on_merge`, the owner's row); this deletes
# the local copies -- never one whose work is not on the default branch, and never anything on a remote.
prune-merged:  ## delete the local branches whose upstream is gone and whose work is on the default branch; PR=<n>: also its branch while at the PR's head -- local only (/post-merge)
# ci: none -- it deletes this clone's own merged branches, and a CI checkout has none
	@$(SYS_PY) scripts/prune_merged.py $(if $(PR),--pr $(PR))

# The deploy gate without a command, for the deploys the Bash guard never sees -- the owner's own
# terminal, a dashboard, a TestFlight upload. The Bash guard runs the same check (scripts/deploy_gate.py)
# on the brief's `Deploy commands:` and `Deploy targets:`; this is the question asked by hand, before any of them.
deploy-check:  ## is the release security verdict and the milestone Tester's verdict current for this tree? TARGET=<class> asks what that target class owes (/going-live cites it)
	@$(SYS_PY) scripts/deploy_gate.py --check $(if $(TARGET),--target $(TARGET))

# The Bash hook runs .claude/hooks/bash_guard.py only when its sha256 is the one .claude/settings.json
# pins; a changed guard refuses every Bash call until the owner re-pins it here and restarts Claude Code.
guard-pin:  ## after editing .claude/hooks/bash_guard.py: write its sha256 into .claude/settings.json and .codex/hooks.json (owner step; restart Claude Code)
	@$(SYS_PY) .claude/hooks/guard_pin.py

# A change the agent may not make -- a workflow, the guard, its settings: the agent writes the proposed files
# under build/owner-bundle/src/, and this prints the patch, its sha256 and the owner's one command.
owner-bundle:  ## a change only the owner applies: its patch, sha256 and one command that checks the sha (make owner-bundle [SRC=<dir>])
# ci: none -- it packs a session's proposed files for the owner; CI proposes none
	@$(SYS_PY) scripts/owner_bundle.py $(if $(SRC),--src $(SRC))

session-check:  ## inside Claude Code: did this session load the project's guards, and is core.hooksPath set? (outside it: nothing to check)
# Claude Code loads .claude/settings.json only from the directory it was started in; started one
# level up, every guard is off and nothing says so. The SessionStart hook leaves a marker this reads.
# ci: none -- only a Claude Code session has a marker to check; in CI it has nothing to read
	@$(SYS_PY) scripts/session_check.py

secrets:  ## gitleaks over the files git tracks -- what a push can carry -- every match redacted (install it: INSTALL.md)
# ci: job secret-scan
	@$(SYS_PY) scripts/secrets_scan.py

#: Every lock under requirements/ (D-177), read from the directory, so a new lock is audited unasked.
LOCKS := $(sort $(wildcard requirements/*.lock))

deps: install  ## every LOCKED dependency, as it installs (D-177), against known advisories (another stack: STACK_DEPS too)
# The M18 repo review's M3. This audited `.`, and pip-audit reads only `[project].dependencies` from
# a pyproject.toml, so pyarrow left the audit when W6 moved it to the `ingest` extra. The locks are
# what every install takes, extras included. No lock fails closed: an audit of nothing would pass.
# CI runs the same audit once the owner applies the patch on #81. Not cached locally (v7.2's net_cache.py
# hashes pyproject.toml and requirements*.txt, not these locks, so a cached pass could outlive a lock change).
# `.deps-accept` (v7.3, the owner's) names the advisories pip-audit ignores, each until its expiry; a bad entry
# is red before the audit runs.
# ci: job dep-audit
	@acc=$$($(SYS_PY) scripts/deps_accept.py) || exit 1; \
		test -n "$(LOCKS)" || { echo "FAIL [deps]: no lock under requirements/ -- the audit would read nothing"; exit 1; }; \
		$(PY) -m pip_audit --strict --disable-pip $$acc $(addprefix -r ,$(LOCKS))
	$(if $(ON_PYTHON),,$(call bound,STACK_DEPS))

slopsquat:  ## seed F.8: DECLARED deps exist on PyPI and are not brand new (offline = non-zero, never clean)
# net_cache.py is local only, as for deps; CI's job runs the check itself, fresh, every time.
# ci: job install-and-governance
	@$(SYS_PY) scripts/net_cache.py fresh slopsquat || { $(SYS_PY) scripts/slopsquat_check.py && $(SYS_PY) scripts/net_cache.py record slopsquat; }


ui-test: install  ## D-175: the iOS UI tests on the simulator, against a local engine (not in check, gate or CI)
	@bash scripts/ui_test.sh

run: install  ## the engine on :8080, serving the repo's own artifact
	@# W-061, found by running it: `make run` is the command `note.txt` tells a developer to use to
	@# reach the engine, and from a clean environment it DID NOT START. `validate_startup_config`
	@# fails closed on an unset `MODEL_RANKING_DB` (nothing to serve) and an unset `APP_BUILD`
	@# (`/health` cannot say which code is live -- L.7). Both refusals are correct; what was wrong
	@# is that the documented command supplied neither, so the only way to run the engine was to
	@# already know something the documentation did not say.
	@#
	@# The defaults are the developer defaults and nothing more: the repo's own artifact, and a
	@# build stamp derived from HEAD so `/health` reports the commit it was started from. `?=`
	@# means an operator who sets either one keeps it -- these do not override a real deployment.
	MODEL_RANKING_DB="$${MODEL_RANKING_DB:-$(CURDIR)/advisor.db}" \
	APP_BUILD="$${APP_BUILD:-dev-$$(git rev-parse --short HEAD 2>/dev/null || echo unknown)}" \
	$(PY) -m uvicorn app.adapter.main:app --host 127.0.0.1 --port 8080 --reload

clean:  ## remove the venv and every tool cache
	rm -rf $(VENV) .pytest_cache .mypy_cache .ruff_cache htmlcov .coverage build/check-fast
	find . -type d -name __pycache__ -exec rm -rf {} +

standup:  ## where are we, in five seconds: what needs the owner, latest process-log entry, open ADRs, plans, git state
	$(call need,bash,print the standup)
	@bash scripts/standup.sh

bootstrap-check:  ## the Stage-0 gate: placeholders, /health, core docs, universal ADRs, brief, what gates a push, CI liveness (advisory)
	$(call need,bash,run the Stage-0 gate)
	@bash scripts/bootstrap-check.sh

# Stage 5.2 go-live gates. Each binds to the DEPLOYED artefact, and each fails LOUDLY until the
# project wires it: a gate that passes before it is wired teaches the team that the board means
# nothing. Refusing one is a legal answer too -- record it in docs/refusals.md with the reason.
cold-start:  ## Stage 5.2: boot against ZERO persisted state, via the deployment's real mechanism
	@test -f docs/cold-start.sh || { \
	  echo "FAIL [cold-start]: docs/cold-start.sh does not exist."; \
	  echo "  This gate says the artefact boots from nothing -- fresh volume, fresh container, the"; \
	  echo "  REAL image, not a repo-local approximation. Nothing is wired, so that claim is false."; \
	  echo "  binds: name the artefact the deployment actually consumes."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@bash docs/cold-start.sh

journey:  ## Stage 5.2: one recorded walkthrough at human speed against the DEPLOYED url (URL=...)
	@test -n "$(URL)" || { \
	  echo "FAIL [journey]: no URL. Usage: make journey URL=https://<deployed>"; \
	  echo "  This gate binds to the DEPLOYED artefact. A journey against localhost is a different"; \
	  echo "  claim about a different object -- that is the NOT-BINDING finding, not a pass."; \
	  exit 1; }
	@test -f docs/journey.sh || { \
	  echo "FAIL [journey]: docs/journey.sh does not exist."; \
	  echo "  Cold entry, credential lifecycle, a paying-customer round trip asserting CONTENT, and"; \
	  echo "  one cross-wave sequence. ~60 lines and one URL, for the best catch ratio we have."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@URL="$(URL)" bash docs/journey.sh

smoke-deps:  ## Stage 5.2 (seed L.8): invoke EACH external dependency for real and inspect the RESULT
	@test -f docs/smoke-deps.sh || { \
	  echo "FAIL [smoke-deps]: docs/smoke-deps.sh does not exist."; \
	  echo "  This gate says every external dependency was invoked for real and its RESULT inspected."; \
	  echo "  Nothing is wired, so that claim is currently false and this build is red on purpose."; \
	  echo "  Write one real call per dependency (model / queue / store / callback), then re-run."; \
	  echo "  Refusing the gate is also a legal answer: record it in docs/refusals.md and say why."; \
	  exit 1; }
	@bash docs/smoke-deps.sh

closes:  ## every filled wave-close checklist, closure report and run record in the tree, checked, and a reviewed release has its Tester -- none is optional
# In DevFlow this is part of `make check`. In model_ranking it is NOT (D-161, kept at the v7.1 upgrade by
# D-199): M1-M15's closure reports and the early wave closes fail today's rules, and the release of
# 2026-10-07 had per-wave Testers (D-172), not a milestone Tester. `wave-check-all` grades the wave closes;
# a closure report is checked at its own closure with `make closure-check FILE=...`; the deploy gate
# (`make deploy-check`) holds the milestone Tester's verdict for the next release.
# v7.2: with CLOSES_CHANGED set (check-fast), only the close records changed on the branch are graded.
	@n=0; rc=0; only=; if [ -n "$$CLOSES_CHANGED" ]; then \
	  only=$$(git diff --name-only $$(git merge-base HEAD $$(git show-ref --verify --hash refs/remotes/origin/HEAD 2>/dev/null) 2>/dev/null || echo HEAD) 2>/dev/null; \
	    git ls-files -o --exclude-standard 2>/dev/null); fi; \
	pick() { [ -f "$$1" ] && { [ -z "$$CLOSES_CHANGED" ] || printf '%s\n' "$$only" | grep -qxF "$$1"; }; }; \
	for f in docs/plans/m*-wave-*-close.md; do pick "$$f" || continue; n=$$((n+1)); \
	  $(SYS_PY) scripts/wave_check.py "$$f" || rc=1; done; \
	for f in docs/closure-report-m*.md; do pick "$$f" || continue; n=$$((n+1)); \
	  $(SYS_PY) scripts/closure_check.py "$$f" || rc=1; done; \
	for f in docs/plans/run-*.md; do pick "$$f" || continue; n=$$((n+1)); \
	  $(SYS_PY) scripts/run_check.py "$$f" || rc=1; done; \
	$(SYS_PY) scripts/closure_check.py --release-records || rc=1; \
	echo "closes: $$n close record(s) checked$${CLOSES_CHANGED:+ (changed since the merge-base only)}"; exit $$rc

closure-check:  ## check one filled milestone closure report (make closure-check FILE=docs/closure-report-mN.md)
# Written only when the milestone Quality Gate is on. A report whose criteria cite no test, or are
# not all passing, is refused.
	@test -n "$(FILE)" || { echo "usage: make closure-check FILE=docs/closure-report-m{N}.md"; exit 2; }
	@test -f "$(FILE)" || { echo "FAIL [closure-check]: $(FILE) missing -- copy docs/closure-report.template.md"; exit 1; }
	@$(SYS_PY) scripts/closure_check.py "$(FILE)"

wave-check:  ## check one filled wave-close checklist (make wave-check FILE=docs/plans/mN-wave-W-close.md)
# It refuses a file that is not a wave checklist, a close without the review verdicts its change
# needs (recomputed from its commit range), and a close whose review verdict is BLOCKING.
	@test -n "$(FILE)" || { echo "usage: make wave-check FILE=docs/plans/m{N}-wave-{W}-close.md"; exit 2; }
	@test -f "$(FILE)" || { echo "FAIL [wave-check]: $(FILE) missing -- copy docs/wave-checklist.template.md"; exit 1; }
	@$(SYS_PY) scripts/wave_check.py "$(FILE)"

run-check:  ## check one run record (make run-check FILE=docs/plans/run-<name>.md)
# An unattended run's one record (/plan-run). It refuses a hollow or inconsistent one: a stacked
# wave with no close record, a closed milestone with a wave still queued, a stop with no row.
	@test -n "$(FILE)" || { echo "usage: make run-check FILE=docs/plans/run-<name>.md"; exit 2; }
	@test -f "$(FILE)" || { echo "FAIL [run-check]: $(FILE) missing -- copy docs/run.template.md"; exit 1; }
	@$(SYS_PY) scripts/run_check.py "$(FILE)"

export-project:  ## produce an INSTALLATION from this distribution package (DEST=/path/to/project; distribution only)
	@test -n "$(DEST)" || { echo "usage: make export-project DEST=/path/to/your-project"; exit 2; }
	@test ! -e "$(DEST)" -o -d "$(DEST)" || { echo "FAIL: $(DEST) exists and is not a directory"; exit 2; }
# Distribution-side, like `falsify`: the exporter never ships, so an installation SAYS so and exits
# non-zero rather than dying on a missing file. The export is refused if any delivered file carries
# the pipeline's internal provenance.
	@if [ -f scripts/export_project.py ]; then $(SYS_PY) scripts/export_project.py "$(DEST)" \
	  && $(SYS_PY) scripts/provenance_check.py "$(DEST)"; else \
	  echo "export-project UNAVAILABLE: this is an installation, not the distribution package."; \
	  echo "  Exporting is how the pipeline PRODUCES a delivery; you are already holding one."; exit 2; fi
	@echo "  now: cd $(DEST) && make install-check"

labels:  ## Stage 0: create the issue-label vocabulary on GitHub, once per repo -- only the missing ones
# Without `gh` it prints the table to create by hand, and exits 2; so does a file path in a Labels cell (#84).
	@$(SYS_PY) scripts/create_labels.py

# Beside husky or pre-commit it leaves their core.hooksPath and adds the pre-push to theirs; it edits no hook it did
# not write (scripts/git_hooks.py). Where it sets core.hooksPath to .githooks, git runs this project's commit-msg
# hook there too (check-fast, check-red or check-docs on every git commit and git merge).
hooks:  ## Stage 0, once per clone: git runs .githooks/pre-push, which runs `make gate`, before every push (the enforcement where CI does not run), and .githooks/commit-msg on every git commit and git merge (check-fast, check-red or check-docs); beside husky or pre-commit, through theirs
	$(call need,git,install the pre-push and commit-msg hooks)
	@$(SYS_PY) scripts/git_hooks.py install

install-check:  ## is this tree a COMPLETE install? (M0-M4 against INSTALL-MANIFEST.md)
	@echo "[install-check] every PROJECT path present, no GP-INTERNAL path leaked"
# The distribution package is not an installation (M0 says so), so here it SAYS it skipped: an
# export is graded as an installation by conformance/test-delivered-tree.py, and the package's own
# manifest (M3) by check-records. It runs with the interpreter found above, which needs no venv:
# run with the venv's, before `make install` had built it, exit 127 was reported as "this tree is
# not a complete install", on the first command a user types.
	@if [ -f .gp-distribution ]; then \
	  echo "install-check SKIPPED: this is the distribution package, not an installation."; \
	  echo "  make export-project DEST=/path produces one; run install-check inside THAT tree."; \
	else \
	  $(SYS_PY) scripts/check_records.py --install . || { \
	  echo "  FAIL: this tree is not a complete install. See INSTALL-MANIFEST.md."; \
	  echo "  A missing PROJECT path means a rule was never read, not that a file is untidy."; exit 1; }; fi

check-records:  ## validate the governance records (frontmatter, references, manifest)
	@$(SYS_PY) scripts/check_records.py --root .

check-records-selftest:  ## prove the validator is not a no-op: it must reject the conformance fixtures
	@$(SYS_PY) scripts/check_records.py --self-test --root .
