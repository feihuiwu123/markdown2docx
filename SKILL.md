---
name: markdown2docx
description: >
  Convert Markdown (.md) files to beautifully formatted Word (.docx) documents
  using pandoc + python-docx post-processing. Use when the user wants to export
  Markdown notes or documents to Word format with professional styling: styled
  table headers, alternating row colors, code block highlighting, Obsidian
  callout boxes, and consistent heading colors.
  Triggers: "export to Word", "convert md to docx", "markdown to word",
  "obsidian to word", "beautify docx", "pandoc word export", "导出Word",
  "markdown转word", "md转docx".
---

# markdown2docx Skill

Converts Markdown → professionally formatted Word documents via pandoc + python-docx post-processing.

## What it does

`pandoc --reference-doc` only inherits style definitions. This skill adds what pandoc cannot:

| Feature | Result |
|---------|--------|
| Table header row | Deep blue background + white bold text, centered |
| Alternating table rows | Light blue-gray striping |
| Table borders + padding | Uniform thin gray borders, comfortable cell padding |
| Code blocks | Gray background + blue left border accent, Courier New 9pt |
| Obsidian callouts `[!info]` `[!warning]` etc. | Color-coded left border + tinted background + icon |
| Headings H1/H2 | Primary blue (#2B579A), bold |
| Headings H3 | Dark gray (#404040), bold |

## Prerequisites

The user must have installed:
- **pandoc** ≥ 3.0: https://pandoc.org/installing.html
- **markdown2docx**: `pip install markdown2docx` (or use the standalone binary)

## CLI Usage

```bash
# Basic conversion
markdown2docx input.md

# Specify output file
markdown2docx input.md -o output.docx

# Add table of contents
markdown2docx input.md -o output.docx --toc

# Use custom reference template
markdown2docx input.md -o output.docx -t my_template.docx

# Beautify-only (post-process an existing pandoc-generated docx)
markdown2docx existing.docx --beautify-only -o beautified.docx

# With image resource path (for notes with attachments)
markdown2docx notes.md -o notes.docx --resource-path ./attachments
```

## Python API

```python
from markdown2docx import beautify

# Post-process an existing docx file
stats = beautify("raw.docx", "output.docx")
# Returns: {"headings": 5, "tables": 2, "code_blocks": 3, "callouts": 4}
```

## When to use this skill

- User says "export my Markdown note to Word"
- User says "convert .md to .docx"
- User has a pandoc-generated docx that looks plain and wants it beautified
- User wants to set up an automated md → docx pipeline
- User is an Obsidian user who wants to share notes as Word documents
- User asks about "markdown to Word" in any language

## When NOT to use this skill

- User wants to **create** a docx from scratch (use the `docx` skill instead)
- User wants **PDF** output (use the `pdf` skill instead)
- User wants to **edit** an existing Word document (use the `docx` skill)
- User wants to convert **docx → Markdown** (reverse direction)

## Supported Markdown features

- All heading levels (H1–H6) with automatic color styling
- Bold, italic, strikethrough, inline code
- Fenced code blocks (all languages, with syntax highlighting via pandoc)
- Pipe tables with automatic header/row styling
- Blockquotes
- All 22 Obsidian callout types: `[!info]`, `[!note]`, `[!tip]`, `[!hint]`, `[!warning]`, `[!caution]`, `[!danger]`, `[!error]`, `[!bug]`, `[!success]`, `[!check]`, `[!done]`, `[!example]`, `[!quote]`, `[!abstract]`, `[!summary]`, `[!todo]`, `[!question]`, `[!faq]`, `[!failure]`, `[!fail]`, `[!missing]`
- Footnotes
- Superscript (`2^10^`) and subscript (`H~2~O`)
- Math equations (`$inline$` and `$$block$$`)
- Images (embedded into the docx)
- Hyperlinks
- Task lists (`- [x]`)
- Table of contents (with `--toc` flag)
- YAML front matter (title, author, date)

## Design tokens

Colors and styles are defined in `markdown2docx/config.py`. To customize:

```python
from markdown2docx.config import COLORS
COLORS["header_bg"] = "1A3C6E"   # Change table header color
COLORS["alt_row"]   = "F5F5F5"   # Change alternating row color
```

## File structure reference

```
markdown2docx/
├── markdown2docx/
│   ├── __init__.py       # Public API: beautify()
│   ├── cli.py            # CLI entry point
│   ├── beautify.py       # Core beautification logic
│   ├── config.py         # Design tokens (colors, callout map)
│   └── filters/
│       └── markdown2docx.lua  # Pandoc Lua filter for Obsidian callouts
├── templates/
│   ├── reference.docx    # Minimal style-only reference template
│   └── build_reference.js
├── examples/
│   └── demo.md           # Demo with all supported features
└── SKILL.md              # This file
```
