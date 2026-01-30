---
name: xlsx-to-pdf
description: 将 Excel 表格转换为 PDF
triggers:
  - "convert.*xlsx.*pdf"
  - "excel.*pdf"
  - "将.*excel.*转为.*pdf"
  - "将.*xlsx.*导出.*pdf"
category: to-pdf
priority: medium
---

# XLSX 转 PDF 技能

## 功能说明

将 Excel (.xlsx) 工作簿转换为 PDF 文件。

## 转换逻辑

XLSX → HTML → PDF

## 使用方法

```
请将 data.xlsx 转换为 PDF
```

或者使用转换命令：
```
/convert data.xlsx data.pdf
```

## 输出格式

每个工作表作为 PDF 中的独立页面，表格格式保留。

## 注意事项

1. **多工作表**: 所有工作表都会包含在 PDF 中
2. **表格样式**: HTML 表格样式，非 Excel 原生样式
3. **公式**: 公式计算结果会被保留
4. **图表**: 图表无法转换

## 替代方案

对于需要精确保留格式的场景，建议：
1. 使用 Microsoft Excel 或 LibreOffice Calc 手动导出
2. 使用在线转换工具
