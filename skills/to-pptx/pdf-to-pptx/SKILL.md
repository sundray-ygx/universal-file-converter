---
name: pdf-to-pptx
description: 将 PDF 文档转换为 PowerPoint 演示文稿
triggers:
  - "convert.*pdf.*pptx"
  - "pdf.*powerpoint"
  - "将.*pdf.*转为.*ppt"
category: to-pptx
priority: medium
---

# PDF 转 PPTX 技能

## 功能说明

将 PDF 文档转换为 PowerPoint (.pptx) 演示文稿。

## 转换逻辑

1. 先将 PDF 转换为 Markdown
2. 然后将 Markdown 转换为 PPTX
3. 每页 PDF 内容作为一张幻灯片的基础

## 使用方法

```
请将 report.pdf 转换为 PowerPoint 演示文稿
```

或者使用转换命令：
```
/convert report.pdf report.pptx
```

## 转换规则

### PDF 页面 → PowerPoint 幻灯片

| PDF 内容 | PowerPoint 结果 |
| -------- | --------------- |
| 第 1 页 | 第 1 张幻灯片 |
| 第 2 页 | 第 2 张幻灯片 |
| ... | ... |

## 输出结构

```markdown
## 幻灯片 1
（来自 PDF 第 1 页内容）

## 幻灯片 2
（来自 PDF 第 2 页内容）
```

## 注意事项

1. **两步转换**: 实际上经过 Markdown 中间格式
2. **布局简化**: PDF 的复杂布局会被简化为纯文本
3. **图片丢失**: PDF 中的图片无法自动转换
4. **手动优化**: 转换后需要手动调整每张幻灯片的内容和布局

## 最佳实践

对于 PDF 到 PPTX 的转换：
1. 先转换为 Markdown 查看内容
2. 手动编辑 Markdown，添加 `---` 幻灯片分隔符
3. 调整每张幻灯片的标题和内容
4. 再转换为 PPTX
