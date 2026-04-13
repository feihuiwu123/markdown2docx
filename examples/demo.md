
---
title: "Bilingual Document Template | 中英文双语文档模板"
author: "Your Name"
date: "2026-04-14"
header-includes: |
  \usepackage{fancyhdr}
  \pagestyle{fancy}
  \fancyhead[C]{English Header | 中文页眉}
  \fancyfoot[C]{Page \thepage | 第 \thepage 页}
---

# Table of Contents | 目录
[TOC]

\newpage

# 1. Level-1 Heading | 一级标题
This is an English paragraph. 这是中文正文段落。It supports **bold**, *italic*, <u>underline</u>, ~~strikethrough~~, and ==highlight== (if supported).

## 1.1 Level-2 Heading | 二级标题
Continue with text. 正文继续。

### Level-3 Heading | 三级标题
More details. 更细的内容。

#### Level-4 Heading | 四级标题
For sub-sections. 通常用于小节。

##### Level-5 Heading | 五级标题
##### Level-6 Heading | 六级标题

\newpage

# 2. Text Formatting | 文本格式
**Bold** **粗体**, *Italic* *斜体*, <u>Underline</u> <u>下划线</u>, ~~Strikethrough~~ ~~删除线~~, ==Highlight== ==高亮==, `Inline code` `行内代码`.

**Superscript & Subscript | 上标和下标**  
H~2~O is water (subscript). 2^10^ = 1024 (superscript).  
H~2~O 是水（下标），2^10^ = 1024（上标）。

**Line break | 换行**  
Two spaces then newline.  
Second line.  
行尾加两个空格然后换行。  
第二行。

**Horizontal Rule | 水平线**  
Above  
---  
Below

\newpage

# 3. Lists | 列表

## 3.1 Unordered List | 无序列表
- Item A | 项目A
- Item B | 项目B
  - Nested item | 嵌套项
  - Nested item | 嵌套项

## 3.2 Ordered List | 有序列表
1. First | 第一
2. Second | 第二
   3. Sub-item A | 子项A
   4. Sub-item B | 子项B

## 3.3 Task List | 任务列表
- [x] Completed task | 已完成任务
- [ ] Incomplete task | 未完成任务
- [ ] Another todo | 另一个待办

## 3.4 Definition List | 定义列表 (HTML fallback)
<dl>
  <dt>Term | 术语</dt>
  <dd>Definition here. | 定义内容。</dd>
  <dt>Another term | 另一个术语</dt>
  <dd>Explanation. | 对应的解释。</dd>
</dl>

\newpage

# 4. Tables | 表格

## 4.1 Basic Table | 基本表格
| English Column | 中文列 | Description |
| -------------- | --- | ----------- |
| Data A         | 数据A | Example     |
| Data B         | 数据B | Example     |
| Data C         | 数据C | Example     |

## 4.2 Table with merged cells (HTML) | 带合并单元格的表格（HTML）
<table border="1">
  <tr>
    <th>Merged row</th>
    <th>Column 2</th>
  </tr>
  <tr>
    <td rowspan="2">Span two rows</td>
    <td>Row1 Col2</td>
  </tr>
  <tr>
    <td>Row2 Col2</td>
  </tr>
  <tr>
    <td colspan="2">Span two columns</td>
  </tr>
</table>

\newpage

# 5. Images | 图片
![English description - 中文描述](https://via.placeholder.com/400x200?text=Sample+Image)

*Figure 1: Placeholder image | 图1：占位图片示例*

\newpage

# 6. Hyperlinks & Bookmarks | 超链接与书签

**External Link | 外部链接**  
[Google](https://www.google.com) | [百度](https://www.baidu.com)

**Internal Anchor | 内部锚点（书签）**  
Jump to [Tables](#4-tables-) (anchor support required). | 跳转到 [表格](#4-tables-)。  
<a name="my-bookmark"></a> A bookmark is placed here. | 这里设置了一个书签位置。  
[Go back to bookmark](#my-bookmark) | [点击回到书签位置](#my-bookmark)

\newpage

# 7. Footnotes, Endnotes & Comments | 脚注、尾注与注释

**Footnote example | 脚注示例**  
This sentence has a footnote.[^1] Another footnote.[^2]

[^1]: English footnote content: Additional explanation.  
    中文脚注内容：这是对第一句话的补充说明。

[^2]: Second footnote. | 第二个脚注。

**Endnote example | 尾注示例**  
Here is an endnote.[^endnote]

[^endnote]: This is an endnote (position may vary). | 这是一个尾注（位置可能因转换器而异）。

**Marginal note (simulated) | 边注/旁注（模拟）**  
<small style="float:right; width:30%; background:#f9f9f9; padding:8px;">**Marginal note**: This appears on the right side. **旁注内容**：右侧注释。</small>  
Normal text continues. 正文不受影响。

\newpage

# 8. Code Blocks | 代码块

```python
def hello_bilingual():
    print("Hello, world! 你好，世界！")
    return True
```

\newpage

# 9. Math Equations | 数学公式

**Inline math | 行内公式**: $E = mc^2$

**Display math | 块级公式**:
$$
\int_{-\infty}^{\infty} e^{-x^2} dx = \sqrt{\pi}
$$

\newpage

# 10. Blockquotes & Citations | 引用与引文

> This is an English quote. 这是一段中文引用。  
> It can span multiple lines. 可以跨多行。

**Citation simulation | 引文模拟**: According to a study (Author, 2020)... | 根据某项研究 (Author, 2020) 指出……

\newpage

# 11. Text Boxes | 文本框

<div style="border: 1px solid #ccc; padding: 10px; background: #f5f5f5; border-radius: 5px;">
  <strong>📦 Text box content | 文本框内容</strong><br>
  This is a simulated text box using HTML div. | 这是一个用 HTML div 模拟的文本框。
</div>

\newpage

# 12. Columns | 分栏

<div style="column-count: 2; column-gap: 20px;">
  <strong>First column content | 第一栏内容</strong><br>
  This text appears in the first column. This text appears in the first column. | 这是左侧/第一栏的文字。文字长度应足够分栏效果。
  <br><br>
  <strong>Second column content | 第二栏内容</strong><br>
  Here is the second column. Here is the second column. | 这里是第二栏。如果转换器支持 CSS 多列，则生效。
</div>

*Note: CSS multi-column support in DOCX conversion may be limited. | 注：转换 DOCX 时对 CSS 多列支持有限。*

\newpage

# 13. Drop Cap | 首字下沉

<p style="text-align: justify;">
  <span style="font-size: 3em; float: left; line-height: 0.8; margin-right: 8px;">E</span>
  nglish drop cap: the first letter "E" is enlarged and dropped. The rest of the text wraps around.
</p>

<p style="text-align: justify;">
  <span style="font-size: 3em; float: left; line-height: 0.8; margin-right: 8px;">中</span>
  文首字下沉效果：第一个字“中”放大并下沉，后续文字环绕。
</p>

\newpage

# 14. Watermark | 水印

> **Note**: Native watermark is not supported in Markdown. You can manually add it after conversion or use a reference document.  
> **说明**：Word 原生水印无法通过纯 Markdown 实现。可以在转换后手动添加，或使用参考文档。

\newpage

# 15. Captions & Cross-references | 图表标题与交叉引用

**Figure example | 图表示例**  
![Example figure | 示例图](https://placehold.co/300x150/3498db/ffffff?text=Figure+Example)
*Figure 1: Placeholder image | 图 1：占位图片示例*

**Table example | 表格示例**  
| ID | Name |
|----|------|
| 1 | Item A |
| 2 | Item B |

<span id="tab:demo">Table 1: Demo table | 表 1：示例表格</span>

**Cross-reference | 交叉引用**  
Please see [Figure 1](#fig:sample) and [Table 1](#tab:demo). Note: anchor links in DOCX require converter support.  
请参见 [图 1](#fig:sample) 和 [表 1](#tab:demo)。注意：DOCX 中锚点链接需要转换器支持。

\newpage

# 16. Headers, Footers & Page Breaks | 页眉页脚与分页

- Headers and footers are defined in the YAML front matter at the beginning of this document (using fancyhdr package). | 页眉和页脚已在文档开头的 YAML 中定义（使用 fancyhdr 包）。
- Manual page breaks use `\newpage` (as shown throughout this template). | 手动分页使用 `\newpage`（如本模板所示）。

\newpage

# Appendix | 附录

## Appendix A: Conversion Command | 附录 A：转换命令

Convert this file to DOCX using Pandoc: | 使用 Pandoc 转换此文件为 DOCX：

```bash
pandoc bilingual_template.md -o output.docx --toc --number-sections
```

Or use the markdown2docx CLI. | 或使用 markdown2docx 命令行工具。

\newpage

# END | 结束
