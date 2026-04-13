"""Design tokens and configuration constants."""

# Color palette — all values are 6-digit hex WITHOUT the '#' prefix.
COLORS = {
    # Table
    "header_bg":      "2B579A",
    "header_text":    "FFFFFF",
    "alt_row":        "F2F6FA",
    "border":         "CCCCCC",
    # Headings
    "heading_12":     "2B579A",
    "heading_3":      "404040",
    # Code block
    "code_bg":        "F5F5F5",
    "code_border":    "2B579A",
    # Callout backgrounds
    "info_bg":        "E8F4FD",
    "warn_bg":        "FEF9E7",
    "error_bg":       "FDEDEC",
    "success_bg":     "EAFAF1",
    "tip_bg":         "F3E8FD",
    # Callout left-border accents
    "info_border":    "2B579A",
    "warn_border":    "F39C12",
    "error_border":   "C0392B",
    "success_border": "27AE60",
    "tip_border":     "7B61FF",
}

# Maps each Obsidian callout type → (bg_key, border_key) in COLORS.
CALLOUT_MAP = {
    "info":     ("info_bg",    "info_border"),
    "note":     ("info_bg",    "info_border"),
    "tip":      ("tip_bg",     "tip_border"),
    "hint":     ("tip_bg",     "tip_border"),
    "warning":  ("warn_bg",    "warn_border"),
    "caution":  ("warn_bg",    "warn_border"),
    "danger":   ("error_bg",   "error_border"),
    "error":    ("error_bg",   "error_border"),
    "bug":      ("error_bg",   "error_border"),
    "success":  ("success_bg", "success_border"),
    "check":    ("success_bg", "success_border"),
    "done":     ("success_bg", "success_border"),
    "example":  ("info_bg",    "info_border"),
    "quote":    ("info_bg",    "info_border"),
    "abstract": ("info_bg",    "info_border"),
    "summary":  ("info_bg",    "info_border"),
    "todo":     ("warn_bg",    "warn_border"),
    "question": ("warn_bg",    "warn_border"),
    "faq":      ("warn_bg",    "warn_border"),
    "failure":  ("error_bg",   "error_border"),
    "fail":     ("error_bg",   "error_border"),
    "missing":  ("error_bg",   "error_border"),
}

# Emoji prefixes displayed in the final document for each callout type.
CALLOUT_ICONS = {
    "info": "\u2139\ufe0f", "note": "\U0001f4dd", "tip": "\U0001f4a1",
    "hint": "\U0001f4a1", "warning": "\u26a0\ufe0f", "caution": "\u26a0\ufe0f",
    "danger": "\u274c", "error": "\u274c", "bug": "\U0001f41b",
    "success": "\u2705", "check": "\u2705", "done": "\u2705",
    "example": "\U0001f4cb", "quote": "\U0001f4ac", "abstract": "\U0001f4c4",
    "summary": "\U0001f4c4", "todo": "\U0001f4cc", "question": "\u2753",
    "faq": "\u2753", "failure": "\u274c", "fail": "\u274c", "missing": "\u274c",
}

# Pandoc paragraph style names that represent code blocks.
CODE_STYLES = frozenset({
    "Source Code", "SourceCode", "Verbatim Char", "Plain Text", "Verbatim",
})
