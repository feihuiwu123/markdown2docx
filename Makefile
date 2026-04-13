# markdown2docx — Makefile
#
# Targets:
#   make install        Install in editable mode (development)
#   make demo           Convert examples/demo.md → examples/demo.docx
#   make build          Build standalone binary for current platform
#   make build-linux    Build Linux binary   (run on Linux)
#   make build-macos    Build macOS binary   (run on macOS)
#   make build-windows  Build Windows .exe   (run on Windows)
#   make clean          Remove build artifacts
#   make lint           Run ruff linter
#   make test           Run tests

PYTHON  := python3
PIP     := $(PYTHON) -m pip
PYINST  := pyinstaller
DIST    := dist

.PHONY: install demo build build-linux build-macos build-windows clean lint test help

## ── Development ──────────────────────────────────────────────────────────────

install:
	$(PIP) install -e ".[dev]"

demo:
	markdown2docx examples/demo.md -o examples/demo.docx --toc
	@echo "Output: examples/demo.docx"

lint:
	ruff check markdown2docx/

test:
	pytest tests/ -v

## ── Build binaries ───────────────────────────────────────────────────────────

build:
	$(PIP) install pyinstaller
	$(PYINST) markdown2docx.spec
	@echo "Binary: $(DIST)/markdown2docx"

build-linux: build
	mv $(DIST)/markdown2docx $(DIST)/markdown2docx-linux
	@echo "Linux binary: $(DIST)/markdown2docx-linux"

build-macos: build
	mv $(DIST)/markdown2docx $(DIST)/markdown2docx-macos
	@echo "macOS binary: $(DIST)/markdown2docx-macos"

build-windows:
	$(PIP) install pyinstaller
	$(PYINST) markdown2docx.spec
	move dist\markdown2docx.exe dist\markdown2docx-windows.exe
	@echo "Windows binary: dist\markdown2docx-windows.exe"

## ── Cleanup ──────────────────────────────────────────────────────────────────

clean:
	rm -rf $(DIST)/ build/ *.egg-info/ __pycache__/ .ruff_cache/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -name "*.pyc" -delete

## ── Help ─────────────────────────────────────────────────────────────────────

help:
	@echo ""
	@echo "markdown2docx — available make targets:"
	@echo ""
	@echo "  install        Install package in editable mode"
	@echo "  demo           Convert examples/demo.md to examples/demo.docx"
	@echo "  build          Build binary for current platform"
	@echo "  build-linux    Build Linux binary (run on Linux)"
	@echo "  build-macos    Build macOS binary (run on macOS)"
	@echo "  build-windows  Build Windows .exe (run on Windows)"
	@echo "  clean          Remove build artifacts"
	@echo "  lint           Run ruff linter"
	@echo "  test           Run pytest"
	@echo ""
