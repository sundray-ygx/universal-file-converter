---
name: docx-to-markdown
description: 将 Microsoft Word (.docx) 文档转换为 Markdown 格式
triggers:
  - "convert.*docx.*markdown"
  - "docx.*md"
  - "word.*markdown"
  - "将.*docx.*转为.*markdown"
  - "将.*word.*转为.*md"
category: to-markdown
priority: high
---

# DOCX 转 Markdown 技能

## 功能说明

将 Microsoft Word (.docx) 文档转换为 Markdown 格式，保留文档结构和格式。

## 支持的转换特性

- **标题层级**: 自动识别 Heading 1-3 并转换为 `#`、`##`、`###`
- **文本格式**: 保留粗体、斜体等基本格式
- **列表**: 转换项目符号和编号列表
- **表格**: 将 Word 表格转换为 Markdown 表格格式
- **段落**: 保持段落结构

## 使用方法

```
请将 document.docx 转换为 Markdown 格式
```

或者使用转换命令：
```
/convert document.docx document.md
```

## 实现细节

该技能使用 `mammoth` 库进行高质量转换，支持自定义样式映射以获得最佳转换效果。

## 转换模式

- **完美模式**: 使用 mammoth 库，保留更多格式细节
- **标准模式**: 使用基础 XML 解析，兼容性更好

## 注意事项

1. 复杂的文档布局（如分栏、文本框）可能无法完美保留
2. 图片会被转换为 Markdown 图片语法，但需要单独保存图片文件
3. 页眉页脚不会被转换
