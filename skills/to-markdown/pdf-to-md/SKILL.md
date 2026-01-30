---
name: pdf-to-markdown
description: 将 PDF 文档转换为 Markdown 格式，支持表格提取
triggers:
  - "convert.*pdf.*markdown"
  - "pdf.*md"
  - "将.*pdf.*转为.*markdown"
category: to-markdown
priority: high
---

# PDF 转 Markdown 技能

## 功能说明

将 PDF 文档转换为 Markdown 格式，保留文本结构和表格。

## 支持的转换特性

- **页面分隔**: 每页标记为独立章节
- **文本提取**: 提取所有可选择的文本
- **表格识别**: 自动识别并转换表格
- **完美模式**: 使用 pdfplumber 获得最佳提取效果

## 使用方法

```
请将 report.pdf 转换为 Markdown
```

或者使用转换命令：
```
/convert report.pdf report.md --quality perfect
```

## 实现细节

### 完美模式 (pdfplumber)
- 精确的文本位置提取
- 智能表格识别
- 保留列结构
- 支持复杂布局

### 标准模式 (pypdf)
- 快速文本提取
- 基本页面分隔
- 兼容性更好

## 输出格式

```markdown
## Page 1

页面标题
========

页面内容...

| 表头1 | 表头2 |
| ----- | ----- |
| 数据1 | 数据2 |

## Page 2

下一页内容...
```

## 注意事项

1. **扫描 PDF**: 对于扫描的 PDF，需要先使用 OCR 工具（如 Tesseract）进行文字识别
2. **图片**: 图片无法自动转换，需要单独提取
3. **复杂布局**: 多栏布局可能无法完美保留
4. **字体样式**: 粗体、斜体等样式信息通常会丢失

## OCR 建议

如果 PDF 是扫描件，推荐工作流程：
1. 使用 OCR 工具将 PDF 转换为可搜索的 PDF
2. 然后再使用本技能进行转换

推荐的 OCR 工具：
- Tesseract OCR
- Adobe Acrobat Pro
- ABBYY FineReader
