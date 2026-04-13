# markdown2docx

> 一条命令，将 Markdown 转换为精美格式的 Word 文档。

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue)](https://www.python.org/)
[![pandoc](https://img.shields.io/badge/pandoc-3.0%2B-green)](https://pandoc.org/)

**[English Documentation →](README.md)**

`pandoc --reference-doc` 只能继承样式定义（字体、字号、间距），但表格仍是普通网格、代码块没有背景色、Obsidian 提示框（callout）被当成纯文本输出。**markdown2docx** 解决了这个问题——先调用 pandoc，再用 python-docx 对生成的 `.docx` 进行后处理，补全 pandoc 无法实现的格式。

| 转换前（仅 pandoc） | 转换后（markdown2docx） |
|---|---|
| 普通表格，无标题行样式 | 蓝色标题行，交替行底色，单元格内边距 |
| 代码块无背景色 | 浅灰背景 + 蓝色左侧边框 |
| `[!warning]` 被当成普通文字 | 黄色边框提示框 + 图标 |
| 标题颜色单一 | H1/H2 蓝色，H3 深灰，全部加粗 |

## 效果预览

**标题样式 — H1/H2 蓝色，H3 深灰，自动生成目录**

![标题预览](docs/preview-headings.png)

**表格 — 深蓝标题行 + 交替行底色**

![表格预览](docs/preview-table.png)

**代码块 — 灰色背景 + 蓝色左侧强调边框**

![代码块预览](docs/preview-code.png)

---

## 功能特性

- **一条命令** 完成 `.md` → 精美 `.docx` 的转换
- **精美表格** — 深蓝标题行、交替行条纹、统一边框
- **代码块美化** — 灰色背景、蓝色左侧强调边框、Courier New 9pt
- **Obsidian 提示框** — 全部 22 种 `[!type]` 类型，颜色编码边框 + 图标
- **标题颜色** — 自动应用设计规范
- **内置模板** — Arial 字体、A4/Letter 页边距、清晰标题层级
- **可自定义** — 替换 `reference.docx` 或覆盖任意颜色变量
- **完美支持 Obsidian** — 专为 Obsidian Markdown 语法设计
- **跨平台** — Windows、macOS、Linux（提供二进制文件 + pip 安装）

---

## 安装方式

### 方式一：独立二进制文件（无需安装 Python）

从 [Releases 页面](https://github.com/yourname/markdown2docx/releases) 下载适合你系统的版本：

| 平台 | 文件 |
|------|------|
| Windows | `markdown2docx-windows.exe` |
| macOS | `markdown2docx-macos` |
| Linux | `markdown2docx-linux` |

macOS / Linux 需先添加执行权限：

```bash
chmod +x markdown2docx-macos   # 或 markdown2docx-linux
./markdown2docx-macos input.md -o output.docx
```

### 方式二：pip 安装

```bash
pip install markdown2docx
```

### 方式三：从源码安装

```bash
git clone https://github.com/yourname/markdown2docx.git
cd markdown2docx
pip install -e .
```

### 前置依赖

- **pandoc ≥ 3.0** — [pandoc.org/installing.html](https://pandoc.org/installing.html)
  - macOS：`brew install pandoc`
  - Windows：从 pandoc.org 下载安装包
  - Linux：`sudo apt install pandoc` 或 `sudo dnf install pandoc`

> **说明**：独立二进制文件已内置 Python 和 python-docx，只需单独安装 pandoc 即可。

---

## 快速开始

```bash
# 将 Markdown 转换为 Word 文档
markdown2docx notes.md

# 指定输出路径
markdown2docx notes.md -o report.docx

# 添加目录
markdown2docx notes.md -o report.docx --toc

# 使用自定义参考模板
markdown2docx notes.md -t my_template.docx

# 仅美化（已有 pandoc 生成的 docx，跳过 pandoc 步骤）
markdown2docx raw.docx --beautify-only -o pretty.docx
```

---

## 与 Obsidian 配合使用

markdown2docx 专为 [Obsidian](https://obsidian.md/) 用户设计，可无缝集成到笔记导出工作流中。

### 手动导出

```bash
# 在 vault 目录内
markdown2docx "我的笔记.md" -o "我的笔记.docx"

# 包含附件图片
markdown2docx "我的笔记.md" -o "我的笔记.docx" --resource-path ./attachments
```

### Shell 别名 / 函数

在 `.zshrc` 或 `.bashrc` 中添加：

```bash
md2word() {
  markdown2docx "$1" -o "${1%.md}.docx" --toc
}
```

之后直接使用：

```bash
md2word "项目方案.md"
```

### Obsidian 社区插件

配合 **Shell Commands** 插件，可在 Obsidian 命令面板中直接触发 `markdown2docx`，实现一键导出。

---

## 命令行参数说明

```
用法：markdown2docx [-h] [-o OUTPUT] [-t TEMPLATE] [--beautify-only]
                    [--toc] [--resource-path PATH]
                    input

位置参数：
  input                 输入的 Markdown 文件（.md），或配合 --beautify-only 使用的 .docx 文件

可选参数：
  -h, --help            显示帮助信息并退出
  -o, --output OUTPUT   输出 .docx 路径（默认：与输入文件同名）
  -t, --template        参考 .docx 模板（默认：内置模板）
  --beautify-only       跳过 pandoc，仅对已有 docx 执行美化
  --toc                 生成目录
  --resource-path PATH  pandoc 额外资源搜索路径（可重复使用）
```

---

## Python API

```python
from markdown2docx import beautify

# 对已有 docx 进行后处理美化
stats = beautify("raw.docx", "output.docx")
print(stats)
# {'headings': 12, 'tables': 3, 'code_blocks': 5, 'callouts': 4}
```

---

## 支持的 Markdown 特性

| 特性 | 语法 | 支持情况 |
|------|------|----------|
| 一至六级标题 | `# ## ###` | ✅ 带样式 |
| 粗体 / 斜体 | `**粗体**` `*斜体*` | ✅ |
| 删除线 | `~~文字~~` | ✅ |
| 行内代码 | `` `code` `` | ✅ |
| 代码块 | ` ```python ``` ` | ✅ 带样式 |
| 表格 | `\| 列 \|` 管道语法 | ✅ 带样式 |
| 引用块 | `> 文字` | ✅ |
| Obsidian 提示框 | `> [!info]` `> [!warning]` | ✅ 全部 22 种 |
| 脚注 | `[^1]` | ✅ |
| 上标 / 下标 | `2^10^` `H~2~O` | ✅ |
| 数学公式 | `$E=mc^2$` `$$...$$` | ✅（需 pandoc） |
| 图片 | `![描述](路径)` | ✅ 嵌入文档 |
| 超链接 | `[文字](url)` | ✅ |
| 任务列表 | `- [x] 已完成` | ✅ |
| 目录 | `--toc` 参数 | ✅ |
| YAML 前置元数据 | `---\ntitle: ...\n---` | ✅ |

---

## 自定义配置

### 修改颜色

所有设计变量位于 `markdown2docx/config.py`：

```python
from markdown2docx.config import COLORS

COLORS["header_bg"]   = "1A3C6E"   # 更深的蓝色表头
COLORS["alt_row"]     = "F0F0F0"   # 中性灰色交替行
COLORS["code_bg"]     = "FAFAFA"   # 接近白色的代码背景
```

### 自定义参考模板

内置的 `templates/reference.docx` 定义了字体族、页面尺寸、页边距和标题样式。使用自定义模板：

1. 用 Word 打开 `templates/reference.docx`
2. 修改样式（开始 → 样式面板）
3. 保存后用 `-t` 参数指定：

```bash
markdown2docx notes.md -t 我的品牌模板.docx
```

或从头重建内置模板：

```bash
cd templates && node build_reference.js reference.docx
```

---

## 提示框类型一览

支持全部 22 种 Obsidian 提示框类型：

| 分类 | 类型 | 颜色 |
|------|------|------|
| 信息 | `[!info]` `[!note]` `[!abstract]` `[!summary]` `[!example]` `[!quote]` | 🔵 蓝色 |
| 提示 | `[!tip]` `[!hint]` | 🟣 紫色 |
| 警告 | `[!warning]` `[!caution]` `[!todo]` `[!question]` `[!faq]` | 🟡 黄色 |
| 危险 | `[!danger]` `[!error]` `[!bug]` `[!failure]` `[!fail]` `[!missing]` | 🔴 红色 |
| 成功 | `[!success]` `[!check]` `[!done]` | 🟢 绿色 |

---

## 项目结构

```
markdown2docx/
├── markdown2docx/
│   ├── __init__.py          # 公共 API：beautify()
│   ├── cli.py               # CLI 入口点
│   ├── beautify.py          # 核心：表格/代码/提示框/标题美化
│   ├── config.py            # 设计变量（所有颜色在此定义）
│   └── filters/
│       └── markdown2docx.lua  # Pandoc Lua 过滤器（处理 Obsidian 提示框）
├── templates/
│   ├── reference.docx       # 仅包含样式的参考模板
│   └── build_reference.js   # 重建脚本（需要 docx npm 包）
├── examples/
│   └── demo.md              # 包含所有支持特性的演示文件
├── .github/
│   └── workflows/
│       └── release.yml      # 跨平台二进制构建（Win/macOS/Linux）
├── SKILL.md                 # AI Skill 定义（供 Claude / Codex 使用）
├── pyproject.toml
├── LICENSE
├── README.md                # 英文文档
└── README_zh.md             # 本文件（中文文档）
```

---

## 工作原理

```
┌──────────┐    pandoc     ┌──────────┐   python-docx   ┌──────────┐
│  .md     │──────────────▶│ raw.docx │────────────────▶│ 精美     │
│（Markdown│  --reference  │（仅样式  │   beautify()    │  .docx   │
│ /Obsidian）  -doc         │  继承）  │                 │          │
└──────────┘               └──────────┘                 └──────────┘
     │                           │                            │
 Markdown +               继承自                       添加格式：
 Obsidian            reference.docx                  • 表头背景色
 提示框              • 字体族                        • 交替行颜色
                     • 字号                          • 代码块背景
                     • 页边距                        • 提示框样式
                     • 标题样式                      • 单元格内边距
```

---

## 本地构建二进制文件

安装 PyInstaller 后构建：

```bash
pip install pyinstaller
pyinstaller markdown2docx.spec
```

或使用 Makefile：

```bash
make build-linux    # Linux 二进制文件
make build-macos    # macOS 二进制文件（在 macOS 上运行）
make build-windows  # Windows .exe（在 Windows 上运行）
```

输出文件位于 `dist/` 目录。

---

## 用作 AI Skill（Claude / Codex）

本仓库中的 `SKILL.md` 将 markdown2docx 定义为一个可复用的 AI Skill。要在 Claude Code 或其他 AI 代理中使用：

1. 将 `SKILL.md` 复制到你的 Claude skills 目录（`~/.claude/skills/markdown2docx/SKILL.md`）
2. Claude 在收到"将 Markdown 导出为 Word"等请求时，将自动调用 `markdown2docx`

---

## 系统要求

- Python ≥ 3.9
- python-docx ≥ 1.1.0
- pandoc ≥ 3.0（完整流水线；`--beautify-only` 模式无需此依赖）

---

## 参与贡献

欢迎提交 Pull Request！入门步骤：

```bash
git clone https://github.com/yourname/markdown2docx.git
cd markdown2docx
pip install -e ".[dev]"
```

提交大型变更前，请先开一个 Issue 进行讨论。

---

## 开源协议

MIT — 详见 [LICENSE](LICENSE)。
