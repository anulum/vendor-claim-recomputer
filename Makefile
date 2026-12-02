# SPDX-License-Identifier: AGPL-3.0-or-later
# Commercial license available
# © Concepts 1996–2026 Miroslav Šotek. All rights reserved.
# © Code 2020–2026 Miroslav Šotek. All rights reserved.
# ORCID: 0009-0009-3560-0851
# Contact: www.anulum.li | protoscience@anulum.li
# VENDOR-CLAIM-RECOMPUTER — repository construction preview
PYTHON ?= python3
.PHONY: check test dev docs security sbom
check: test
	$(PYTHON) tools/preflight.py
test:
	$(PYTHON) -m unittest discover -s tests
dev:
	test "$$(python -c 'import platform;print(platform.python_version())')" = 3.13.16
	python -m venv .venv
	.venv/bin/python -m pip install --require-hashes --no-deps --only-binary=:all: -r requirements-dev.txt
docs:
	.venv/bin/mkdocs build --strict --site-dir .artifacts/site
security:
	.venv/bin/bandit -r tools
	.venv/bin/pip-audit --require-hashes --no-deps -r requirements-dev.txt
sbom:
	mkdir -p .artifacts
	.venv/bin/cyclonedx-py requirements requirements-dev.txt --output-format JSON -o .artifacts/dev-sbom.json
