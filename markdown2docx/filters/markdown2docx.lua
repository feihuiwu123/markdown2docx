--[[
  obsidian_callouts.lua - Pandoc Lua Filter
  ==========================================
  处理 Obsidian 风格的 callout 提示框，
  将 > [!info] 等语法转换为带自定义样式的 Div 块。
  
  用法: pandoc input.md --lua-filter=obsidian_callouts.lua -o output.docx
  
  注意: 此 filter 仅做结构转换，配合 docx_beautify.py 使用效果最佳。
  单独使用时，callout 会被转为带 "custom-style" 属性的段落，
  reference-doc 中需要预定义对应样式才能生效。
]]

-- Callout 类型到显示名称的映射
local callout_titles = {
  info = "ℹ️ 信息",
  note = "📝 备注",
  tip = "💡 提示",
  hint = "💡 提示",
  warning = "⚠️ 警告",
  caution = "⚠️ 注意",
  danger = "❌ 危险",
  error = "❌ 错误",
  bug = "🐛 Bug",
  success = "✅ 成功",
  check = "✅ 完成",
  done = "✅ 已完成",
  example = "📋 示例",
  quote = "💬 引用",
  abstract = "📄 摘要",
  summary = "📄 摘要",
  todo = "📌 待办",
  question = "❓ 问题",
  faq = "❓ FAQ",
  failure = "❌ 失败",
  fail = "❌ 失败",
  missing = "❌ 缺失",
}

function BlockQuote(el)
  -- 获取 blockquote 的第一个块元素
  if #el.content == 0 then return nil end
  
  local first_block = el.content[1]
  if first_block.t ~= "Para" and first_block.t ~= "Plain" then
    return nil
  end
  
  -- 提取第一个内联元素的文本
  local first_text = pandoc.utils.stringify(first_block)
  
  -- 匹配 [!type] 模式
  local callout_type = first_text:match("^%[!(%w+)%]")
  if not callout_type then return nil end
  
  callout_type = callout_type:lower()
  
  -- 获取标题（[!type] 后面的文字）
  local title = first_text:match("^%[!%w+%]%s*(.*)")
  if not title or title == "" then
    title = callout_titles[callout_type] or callout_type:upper()
  end
  
  -- 重建内容：用标题替换第一段的 [!type] 标记
  local new_content = pandoc.List()
  
  -- 添加标题段落（加粗）
  local title_para = pandoc.Para({pandoc.Strong({pandoc.Str("[!" .. callout_type .. "] " .. title)})})
  new_content:insert(title_para)
  
  -- 添加剩余段落
  for i = 2, #el.content do
    new_content:insert(el.content[i])
  end
  
  -- 返回带自定义样式属性的 Div
  -- docx_beautify.py 会根据 class 名称应用颜色
  local div = pandoc.Div(new_content, pandoc.Attr("", {"callout-" .. callout_type}))
  
  -- 对于 docx 输出，设置 custom-style 以便 reference-doc 样式生效
  div.attributes["custom-style"] = "Block Text"
  
  return div
end
