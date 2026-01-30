---
name: html-to-docx
description: 将 HTML 转换为 Word 文档
triggers:
  - "convert.*html.*docx"
  - "网页.*word"
  - "将.*html.*转为.*word"
  - "将.*网页.*转为.*docx"
category: to-docx
priority: medium
---

# HTML 转 DOCX 技能

## 功能说明

将 HTML 文件转换为 Microsoft Word (.docx) 格式。

## 转换逻辑

1. 先将 HTML 转换为 Markdown
2. 然后将 Markdown 转换为 DOCX

## 使用方法

```
请将 page.html 转换为 Word 文档
```

或者使用转换命令：
```
/convert page.html page.docx
```

## 支持的 HTML 元素

| HTML 元素 | Word 结果 |
| --------- | --------- |
| `<h1>` - `<h6>` | 标题样式 |
| `<p>` | 普通段落 |
| `<ul>`, `<ol>` | 列表 |
| `<strong>` | 粗体 |
| `<em>` | 斜体 |
| `<a>` | 纯文本（链接丢失） |

## 注意事项

1. **两步转换**: 经过 Markdown 中间格式
2. **样式简化**: 复杂 CSS 样式会丢失
3. **表格**: HTML 表格可能无法完美转换
4. **图片**: 需要单独处理图片资源

## 替代方案

对于复杂的 HTML 文档，建议：
1. 先转换为 Markdown
2. 手动编辑调整格式
3. 再转换为 Word
