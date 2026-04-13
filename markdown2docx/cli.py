"""CLI entry point: markdown2docx command."""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from .beautify import beautify

_PKG_DIR = Path(__file__).resolve().parent
_DEFAULT_TEMPLATE = _PKG_DIR.parent / "templates" / "reference.docx"
_LUA_FILTER = _PKG_DIR / "filters" / "markdown2docx.lua"


def _find_pandoc() -> str | None:
    return shutil.which("pandoc")


def _run_pandoc(
    input_file: Path,
    raw_output: Path,
    template: Path,
    extra_args: list[str] | None = None,
) -> None:
    cmd = [
        "pandoc", str(input_file),
        "-f", "markdown+pipe_tables+hard_line_breaks",
        "--reference-doc", str(template),
        "--highlight-style", "kate",
        "--wrap", "none",
        "-t", "docx",
        "-o", str(raw_output),
    ]
    if _LUA_FILTER.exists():
        cmd += ["--lua-filter", str(_LUA_FILTER)]
    if extra_args:
        cmd += extra_args
    subprocess.run(cmd, check=True)


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="markdown2docx",
        description="Markdown → beautifully formatted Word document (via pandoc + python-docx)",
    )
    parser.add_argument("input", help="Input Markdown file (.md)")
    parser.add_argument(
        "-o", "--output",
        help="Output docx path (default: same name as input with .docx)",
    )
    parser.add_argument(
        "-t", "--template",
        help="Reference docx template (default: built-in template)",
    )
    parser.add_argument(
        "--beautify-only",
        action="store_true",
        help="Skip pandoc, only run beautification on an existing docx",
    )
    parser.add_argument(
        "--toc", action="store_true",
        help="Include table of contents",
    )
    parser.add_argument(
        "--resource-path",
        action="append", default=[],
        help="Extra resource paths for pandoc (repeatable)",
    )
    args = parser.parse_args(argv)

    input_path = Path(args.input).resolve()
    if not input_path.exists():
        print(f"Error: file not found: {input_path}", file=sys.stderr)
        sys.exit(1)

    # Resolve output path
    if args.output:
        output_path = Path(args.output).resolve()
    else:
        output_path = input_path.with_suffix(".docx")

    # Resolve template
    template = Path(args.template).resolve() if args.template else _DEFAULT_TEMPLATE
    if not template.exists():
        print(f"Warning: template not found: {template}, using pandoc default", file=sys.stderr)
        template = None

    # --- beautify-only mode ---
    if args.beautify_only:
        print(f"Beautifying: {input_path}")
        stats = beautify(str(input_path), str(output_path))
        _print_stats(stats)
        print(f"\nDone: {output_path}")
        return

    # --- full pipeline ---
    if not _find_pandoc():
        print("Error: pandoc not found. Install: https://pandoc.org/installing.html", file=sys.stderr)
        sys.exit(1)

    # Step 1: pandoc
    print(f"[1/2] Pandoc: {input_path.name} → docx")
    with tempfile.NamedTemporaryFile(suffix=".docx", delete=False) as tmp:
        raw_path = Path(tmp.name)

    extra = []
    if args.toc:
        extra += ["--toc", "--toc-depth=3"]
    for rp in args.resource_path:
        extra += ["--resource-path", rp]
    # Always add input file's directory as resource path
    extra += ["--resource-path", str(input_path.parent)]

    try:
        _run_pandoc(input_path, raw_path, template, extra)
    except subprocess.CalledProcessError:
        print("Error: pandoc failed", file=sys.stderr)
        raw_path.unlink(missing_ok=True)
        sys.exit(1)

    # Step 2: beautify
    print(f"[2/2] Beautify: tables, code blocks, callouts")
    stats = beautify(str(raw_path), str(output_path))
    raw_path.unlink(missing_ok=True)

    _print_stats(stats)
    print(f"\nDone: {output_path}")


def _print_stats(stats: dict[str, int]) -> None:
    labels = {
        "headings": "标题",
        "tables": "表格",
        "code_blocks": "代码块",
        "callouts": "提示框",
    }
    parts = [f"{labels.get(k, k)} {v}" for k, v in stats.items() if v > 0]
    if parts:
        print(f"  Beautified: {', '.join(parts)}")


if __name__ == "__main__":
    main()
