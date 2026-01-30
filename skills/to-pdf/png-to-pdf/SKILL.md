---
name: png-to-pdf
description: 将图片转换为 PDF 文档
triggers:
  - "convert.*png.*pdf"
  - "图片.*pdf"
  - "将.*图片.*转为.*pdf"
category: to-pdf
priority: low
---

# PNG 转 PDF 技能

## 功能说明

将 PNG/JPG/JPEG 图片转换为 PDF 文档。

## 转换逻辑

将图片嵌入到 PDF 页面中，自动适配页面大小。

## 使用方法

```
请将 image.png 转换为 PDF
```

或者使用转换命令：
```
/convert image.png image.pdf
```

## 支持的图片格式

- PNG
- JPG/JPEG

## 注意事项

1. **单张图片**: 每次转换处理一张图片
2. **页面适配**: 图片会自动缩放以适应 PDF 页面
3. **多张图片**: 需要分别转换后使用其他工具合并

## 批量转换

如需将多张图片合并为一个 PDF，可以：

```bash
# 使用 imagemagick
convert *.png output.pdf
```
