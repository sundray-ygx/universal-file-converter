---
name: pptx-to-pdf
description: 将 PowerPoint 演示文稿转换为 PDF
triggers:
  - "convert.*pptx.*pdf"
  - "powerpoint.*pdf"
  - "将.*ppt.*转为.*pdf"
  - "将.*演示文稿.*导出.*pdf"
category: to-pdf
priority: medium
---

# PPTX 转 PDF 技能

## 功能说明

将 PowerPoint (.pptx) 演示文稿转换为 PDF 文件。

## 转换逻辑

PPTX → HTML → PDF

## 使用方法

```
请将 presentation.pptx 转换为 PDF
```

或者使用转换命令：
```
/convert presentation.pptx presentation.pdf
```

## 输出格式

每张幻灯片作为 PDF 中的独立页面。

## 注意事项

1. **简化转换**: 幻灯片布局会简化
2. **动画丢失**: 所有动画和切换效果会丢失
3. **图片**: 可能无法正确嵌入
4. **格式差异**: 与 PowerPoint 导出的 PDF 可能有差异

## 替代方案

对于需要精确保留格式的场景，建议：
1. 使用 Microsoft PowerPoint 或 LibreOffice Impress 手动导出
2. 使用在线转换工具
