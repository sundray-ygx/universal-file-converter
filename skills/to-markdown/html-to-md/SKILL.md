---
name: html-to-markdown
description: 将 HTML 网页转换为 Markdown 格式
triggers:
  - "convert.*html.*markdown"
  - "html.*md"
  - "网页.*转.*markdown"
  - "将.*html.*转为.*md"
category: to-markdown
priority: high
---

# HTML 转 Markdown 技能

## 功能说明

将 HTML 文件或网页内容转换为 Markdown 格式，保留文档结构。

## 支持的转换特性

- **标题转换**: h1-h6 转换为 `#` 标题
- **链接**: 转换为 `[文本](URL)` 格式
- **图片**: 转换为 `![alt](src)` 格式
- **列表**: 有序和无序列表转换
- **文本格式**: 粗体、斜体等
- **表格**: HTML 表格转 Markdown 表格

## 使用方法

```
请将 page.html 转换为 Markdown
```

或者使用转换命令：
```
/convert page.html page.md
```

## 实现细节

该技能优先使用 `html2text` 库进行高质量转换，回退使用 `BeautifulSoup` 进行基本解析。

## 转换对照表

| HTML 元素 | Markdown 语法 |
| --------- | ------------- |
| `<h1>` | `# 标题` |
| `<h2>` | `## 标题` |
| `<strong>` | `**粗体**` |
| `<em>` | `*斜体*` |
| `<a href="...">` | `[链接](URL)` |
| `<img src="...">` | `![描述](URL)` |
| `<ul>` | `- 列表项` |
| `<ol>` | `1. 列表项` |

## 注意事项

1. **CSS 样式**: 所有样式信息会丢失
2. **JavaScript**: 脚本内容和动态生成的内容无法转换
3. **嵌入式内容**: 视频、音频等多媒体内容只保留链接
4. **复杂布局**: 浮动、定位等布局会影响转换效果
