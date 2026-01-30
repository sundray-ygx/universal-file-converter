---
name: docx-to-pptx
description: 将 Word 文档转换为 PowerPoint 演示文稿
triggers:
  - "convert.*docx.*pptx"
  - "word.*powerpoint"
  - "将.*word.*转为.*ppt"
  - "将.*docx.*制作.*演示文稿"
category: to-pptx
priority: medium
---

# DOCX 转 PPTX 技能

## 功能说明

将 Microsoft Word (.docx) 文档转换为 PowerPoint (.pptx) 演示文稿。

## 转换逻辑

1. 先将 DOCX 转换为 Markdown
2. 然后将 Markdown 转换为 PPTX
3. 段落标题作为幻灯片标题
4. 段落内容作为幻灯片内容

## 使用方法

```
请将 document.docx 转换为 PowerPoint 演示文稿
```

或者使用转换命令：
```
/convert document.docx document.pptx
```

## 转换规则

### Word 结构 → PowerPoint 幻灯片

| Word 内容 | PowerPoint 结果 |
| --------- | --------------- |
| 标题 1 (Heading 1) | 新幻灯片标题 |
| 标题 2 (Heading 2) | 新幻灯片标题 |
| 正文段落 | 幻灯片内容 |
| 列表 | 幻灯片列表项 |

## 建议的 Word 文档结构

为了获得最佳转换效果，建议按以下结构组织 Word 文档：

```
标题 1：第一张幻灯片
─────────────────────
这是第一张幻灯片的内容。

标题 2：第二张幻灯片
─────────────────────
- 要点一
- 要点二
- 要点三

标题 3：第三张幻灯片
─────────────────────
更多内容...
```

## 注意事项

1. **两步转换**: 实际上经过 Markdown 中间格式
2. **格式丢失**: 复杂格式（如表格、图片）可能无法完美转换
3. **手动调整**: 转换后通常需要手动调整幻灯片布局

## 替代方案

如果需要更精确的控制，建议：
1. 先将 DOCX 转换为 MD
2. 手动编辑 MD，添加 `---` 幻灯片分隔符
3. 再将 MD 转换为 PPTX
