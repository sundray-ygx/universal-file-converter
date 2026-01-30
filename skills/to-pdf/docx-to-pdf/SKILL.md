---
name: docx-to-pdf
description: 将 Word 文档转换为 PDF
triggers:
  - "convert.*docx.*pdf"
  - "word.*pdf"
  - "将.*word.*转为.*pdf"
  - "将.*docx.*导出.*pdf"
category: to-pdf
priority: high
---

# DOCX 转 PDF 技能

## 功能说明

将 Microsoft Word (.docx) 文档转换为 PDF 文件。

## 转换逻辑

DOCX → HTML → PDF

## 使用方法

```
请将 document.docx 转换为 PDF
```

或者使用转换命令：
```
/convert document.docx document.pdf
```

## 注意事项

1. **两步转换**: 经过 HTML 中间格式
2. **依赖库**: 需要 `weasyprint` 库
3. **格式简化**: 复杂格式可能无法完美保留
4. **图片**: 图片需要是可访问的路径

## 替代方案

对于需要精确保留格式的场景，建议：
1. 使用 Microsoft Word 或 LibreOffice 手动转换
2. 使用在线转换工具
