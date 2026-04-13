# markdown2docx

> Markdown → beautifully formatted Word documents, in one command.

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![pandoc](https://img.shields.io/badge/pandoc-3.0%2B-green)](https://pandoc.org/)

**[中文文档 →](README_zh.md)**

`pandoc --reference-doc` inherits style definitions (fonts, sizes, spacing) but leaves tables as plain grids, code blocks without backgrounds, and Obsidian callouts as raw text. **markdown2docx** fixes this. It runs pandoc, then post-processes the `.docx` with python-docx to add the formatting pandoc cannot.

| Before (pandoc only) | After (markdown2docx) |
|---|---|
| Plain table, no header styling | Blue header row, alternating row colors, padded cells |
| Code block with no background | Gray background + blue left accent border |
| `[!warning]` text dumped raw | Yellow-bordered callout box with icon |
| Plain heading colors | H1/H2 blue, H3 dark gray, all bold |

## Preview

**Headings — H1/H2 in blue, H3 in dark gray, with TOC**

![Headings preview](docs/preview-headings.png)

**Tables — dark blue header row, alternating row striping**

![Table preview](docs/preview-table.png)

**Code blocks — gray background + blue left accent border**

![Code blocks preview](docs/preview-code.png)

---

## Features

- **One command** converts `.md` → styled `.docx`
- **Beautiful tables** — dark blue header row, alternating row striping, uniform borders
- **Code blocks** — gray background, blue left accent, Courier New 9pt
- **Obsidian callouts** — all 22 `[!type]` callout types with color-coded borders and icons
- **Heading colors** — consistent design system applied automatically
- **Built-in template** — Arial font, A4/Letter margins, clean heading hierarchy
- **Customizable** — swap out `reference.docx` or override any color token
- **Works with Obsidian** — designed for Obsidian Markdown syntax
- **Cross-platform** — Windows, macOS, Linux (binary releases + pip install)

---

## Installation

### Option 1: Standalone binary (no Python required)

Download the latest release for your platform from the [Releases page](https://github.com/yourname/markdown2docx/releases):

| Platform | File |
|----------|------|
| Windows  | `markdown2docx-windows.exe` |
| macOS    | `markdown2docx-macos` |
| Linux    | `markdown2docx-linux` |

Make it executable (macOS/Linux):

```bash
chmod +x markdown2docx-macos   # or markdown2docx-linux
./markdown2docx-macos input.md -o output.docx
```

### Option 2: pip install

```bash
pip install markdown2docx
```

### Option 3: Install from source

```bash
git clone https://github.com/yourname/markdown2docx.git
cd markdown2docx
pip install -e .
```

### Prerequisites

- **pandoc ≥ 3.0** — [pandoc.org/installing.html](https://pandoc.org/installing.html)
  - macOS: `brew install pandoc`
  - Windows: download installer from pandoc.org
  - Linux: `sudo apt install pandoc` or `sudo dnf install pandoc`

> **Note**: The standalone binary bundles Python and python-docx; only pandoc needs to be installed separately.

---

## Quick Start

```bash
# Convert a markdown file to Word
markdown2docx notes.md

# Specify output path
markdown2docx notes.md -o report.docx

# Add table of contents
markdown2docx notes.md -o report.docx --toc

# Use a custom reference template
markdown2docx notes.md -t my_template.docx

# Beautify an existing pandoc-generated docx (skip pandoc step)
markdown2docx raw.docx --beautify-only -o pretty.docx
```

---

## Usage with Obsidian

markdown2docx is designed to work seamlessly with [Obsidian](https://obsidian.md/). Add it to your vault's export workflow:

### Manual export

```bash
# From inside your vault
markdown2docx "My Note.md" -o "My Note.docx"

# With images referenced in the note
markdown2docx "My Note.md" -o "My Note.docx" --resource-path ./attachments
```

### Shell alias / function

Add to your `.zshrc` or `.bashrc`:

```bash
# Quick export from anywhere in your vault
md2word() {
  markdown2docx "$1" -o "${1%.md}.docx" --toc
}
```

Then use it as:

```bash
md2word "Project Proposal.md"
```

### Obsidian community plugins

Use alongside the **Shell Commands** plugin to trigger `markdown2docx` directly from Obsidian's command palette.

---

## All CLI Options

```
usage: markdown2docx [-h] [-o OUTPUT] [-t TEMPLATE] [--beautify-only]
                     [--toc] [--resource-path PATH]
                     input

positional arguments:
  input                 Input Markdown file (.md) or docx (with --beautify-only)

options:
  -h, --help            show this help message and exit
  -o, --output OUTPUT   Output .docx path (default: same name as input)
  -t, --template TEMPLATE
                        Reference .docx template (default: built-in template)
  --beautify-only       Skip pandoc; only run beautification on an existing docx
  --toc                 Include a table of contents
  --resource-path PATH  Extra resource search path for pandoc (repeatable)
```

---

## Python API

```python
from markdown2docx import beautify

# Post-process an existing docx
stats = beautify("raw.docx", "output.docx")
print(stats)
# {'headings': 12, 'tables': 3, 'code_blocks': 5, 'callouts': 4}
```

---

## Supported Markdown Features

| Feature | Syntax | Support |
|---------|--------|---------|
| Headings H1–H6 | `# ## ###` | ✅ Styled |
| Bold / Italic | `**bold**` `*italic*` | ✅ |
| Strikethrough | `~~text~~` | ✅ |
| Inline code | `` `code` `` | ✅ |
| Fenced code blocks | ` ```python ``` ` | ✅ Styled |
| Tables | `\| col \|` pipe syntax | ✅ Styled |
| Blockquotes | `> text` | ✅ |
| Obsidian callouts | `> [!info]` `> [!warning]` | ✅ All 22 types |
| Footnotes | `[^1]` | ✅ |
| Superscript / Subscript | `2^10^` `H~2~O` | ✅ |
| Math equations | `$E=mc^2$` `$$...$$` | ✅ (requires pandoc) |
| Images | `![alt](path)` | ✅ Embedded |
| Hyperlinks | `[text](url)` | ✅ |
| Task lists | `- [x] done` | ✅ |
| Table of contents | `--toc` flag | ✅ |
| YAML front matter | `---\ntitle: ...\n---` | ✅ |

---

## Customization

### Override colors

All design tokens live in `markdown2docx/config.py`:

```python
from markdown2docx.config import COLORS

COLORS["header_bg"]   = "1A3C6E"   # Darker blue header
COLORS["alt_row"]     = "F0F0F0"   # Neutral gray row striping
COLORS["code_bg"]     = "FAFAFA"   # Near-white code background
```

### Custom reference template

The built-in `templates/reference.docx` defines font family, page size, margins, and heading styles. To use your own:

1. Open `templates/reference.docx` in Word
2. Modify styles (Home → Styles panel)
3. Save and pass it with `-t`:

```bash
markdown2docx notes.md -t my_brand.docx
```

Or rebuild the built-in template from scratch:

```bash
cd templates && node build_reference.js reference.docx
```

---

## Callout Types

All 22 Obsidian callout types are supported:

| Category | Types | Color |
|----------|-------|-------|
| Info | `[!info]` `[!note]` `[!abstract]` `[!summary]` `[!example]` `[!quote]` | 🔵 Blue |
| Tip | `[!tip]` `[!hint]` | 🟣 Purple |
| Warning | `[!warning]` `[!caution]` `[!todo]` `[!question]` `[!faq]` | 🟡 Yellow |
| Danger | `[!danger]` `[!error]` `[!bug]` `[!failure]` `[!fail]` `[!missing]` | 🔴 Red |
| Success | `[!success]` `[!check]` `[!done]` | 🟢 Green |

---

## Project Structure

```
markdown2docx/
├── markdown2docx/
│   ├── __init__.py          # Public API: beautify()
│   ├── cli.py               # CLI entry point
│   ├── beautify.py          # Core: table / code / callout / heading styling
│   ├── config.py            # Design tokens (all colors here)
│   └── filters/
│       └── markdown2docx.lua  # Pandoc Lua filter for Obsidian callouts
├── templates/
│   ├── reference.docx       # Style-only reference template
│   └── build_reference.js   # Rebuild script (requires docx npm package)
├── examples/
│   └── demo.md              # All features demonstrated
├── .github/
│   └── workflows/
│       └── release.yml      # Cross-platform binary builds (Win/macOS/Linux)
├── SKILL.md                 # AI skill definition (for Claude / Codex)
├── pyproject.toml
├── LICENSE
├── README.md                # This file (English)
└── README_zh.md             # Chinese documentation
```

---

## How It Works

```
┌──────────┐    pandoc     ┌──────────┐   python-docx   ┌──────────┐
│  .md     │──────────────▶│ raw.docx │────────────────▶│ pretty   │
│ (Markdown│  --reference  │ (styles  │   beautify()    │  .docx   │
│  / Obsid.)  -doc         │  only)   │                 │          │
└──────────┘               └──────────┘                 └──────────┘
     │                           │                            │
 Markdown +                 inherits from               adds formatting:
 Obsidian               reference.docx                • table header bg
 callouts               • font family                 • alternating rows
                        • font sizes                  • code block bg
                        • page margins                • callout boxes
                        • heading styles              • cell padding
```

---

## Building Binaries Locally

Install PyInstaller and build:

```bash
pip install pyinstaller
pyinstaller markdown2docx.spec
```

Or use the Makefile:

```bash
make build-linux    # Linux binary
make build-macos    # macOS binary (run on macOS)
make build-windows  # Windows .exe (run on Windows or via Wine)
```

Binaries output to `dist/`.

---

## Use as an AI Skill (Claude / Codex)

The `SKILL.md` file in this repository defines markdown2docx as a reusable AI skill. To use it with Claude Code or other AI agents:

1. Copy `SKILL.md` into your Claude skills directory (`~/.claude/skills/markdown2docx/SKILL.md`)
2. Claude will now know to invoke `markdown2docx` when you ask to export Markdown to Word

---

## Requirements

- Python ≥ 3.9
- python-docx ≥ 1.1.0
- pandoc ≥ 3.0 (for full pipeline; not required for `--beautify-only`)

---

## Contributing

Pull requests are welcome! To get started:

```bash
git clone https://github.com/yourname/markdown2docx.git
cd markdown2docx
pip install -e ".[dev]"
```

Please open an issue before submitting a large change.

---

## License

MIT — see [LICENSE](LICENSE).
