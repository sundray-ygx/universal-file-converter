---
name: pptx-to-markdown
description: 将 PowerPoint (.pptx) 演示文稿转换为 Markdown 格式
triggers:
  - "convert.*pptx.*markdown"
  - "convert.*powerpoint.*md"
  - "pptx.*slides"
  - "将.*ppt.*转为.*markdown"
  - "将.*演示文稿.*转为.*md"
category: to-markdown
priority: high
---

# PPTX 转 Markdown 技能

## 功能说明

将 PowerPoint (.pptx) 演示文稿转换为 Markdown 格式，每张幻灯片作为独立章节。

## 支持的转换特性

- **幻灯片分隔**: 每张幻灯片标记为独立章节
- **标题提取**: 识别幻灯片标题并转换为三级标题
- **文本内容**: 提取所有文本框内容
- **层次结构**: 保留内容的基本层次

## 使用方法

```
请将 presentation.pptx 转换为 Markdown
```

或者使用转换命令：
```
/convert presentation.pptx presentation.md
```

## 实现细节

该技能使用 `python-pptx` 库解析 PowerPoint 文件，遍历所有幻灯片并提取文本内容。

## 输出格式

```markdown
## Slide 1

### 幻灯片标题

幻灯片内容...

## Slide 2

### 另一张标题

更多内容...
```

## 注意事项

1. 图片和图形无法转换
2. 动画和切换效果会丢失
3. 布局和设计元素无法保留
4. 复杂的 SmartArt 图表会被转换为文本
