# -*- mode: python ; coding: utf-8 -*-
#
# PyInstaller spec for markdown2docx
#
# Build:
#   pyinstaller markdown2docx.spec
#
# Output: dist/markdown2docx  (or dist/markdown2docx.exe on Windows)

import sys
from pathlib import Path

block_cipher = None

# ── Collect data files ────────────────────────────────────────────────────────
# Include the Lua filter and the reference template inside the binary bundle
datas = [
    ("markdown2docx/filters/markdown2docx.lua", "markdown2docx/filters"),
    ("templates/reference.docx",                "templates"),
]

# ── Main analysis ─────────────────────────────────────────────────────────────
a = Analysis(
    ["markdown2docx/__main__.py"],
    pathex=[],
    binaries=[],
    datas=datas,
    hiddenimports=[
        "docx",
        "docx.oxml",
        "docx.oxml.ns",
        "docx.shared",
        "docx.enum.text",
        "lxml",
        "lxml.etree",
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[
        "tkinter",
        "matplotlib",
        "numpy",
        "pandas",
        "PIL",
        "scipy",
        "pytest",
    ],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name="markdown2docx",
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,          # Compress with UPX if available (smaller binary)
    upx_exclude=[],
    runtime_tmpdir=None,
    console=True,      # CLI tool — keep console output
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon=None,         # Set to "icon.ico" / "icon.icns" if you have one
)
