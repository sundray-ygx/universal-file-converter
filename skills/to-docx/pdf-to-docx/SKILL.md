---
name: pdf-to-docx
description: 将 PDF 转换为 Word 文档
triggers:
  - "convert.*pdf.*docx"
  - "pdf.*word"
  - "将.*pdf.*转为.*word"
category: to-docx
priority: high
---

# PDF 转 DOCX 技能

## 功能说明

将 PDF 文档转换为 Microsoft Word (.docx) 格式，保留文档内容。

## 转换逻辑

1. 先将 PDF 转换为 Markdown
2. 然后将 Markdown 转换为 DOCX
3. 保留页面结构和内容

## 使用方法

```
请将 report.pdf 转换为 Word 文档
```

或者使用转换命令：
```
/convert report.pdf report.docx
```

## 转换特性

### 完美模式 (pdfplumber)
- 精确提取文本
- 识别表格结构
- 保留段落层次

### 输出结构

```markdown
## Page 1

第一页内容...

## Page 2

第二页内容...
```

## 注意事项

1. **两步转换**: 经过 Markdown 中间格式
2. **图片**: PDF 中的图片无法自动嵌入到 Word 文档
3. **复杂布局**: 多栏、浮动元素会简化为线性布局
4. **字体样式**: 粗体、斜体等样式可能丢失
5. **手动调整**: 转换后通常需要手动调整格式

## 扫描 PDF

对于扫描的 PDF，需要先使用 OCR 工具进行文字识别。
