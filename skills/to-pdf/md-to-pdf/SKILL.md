---
name: md-to-pdf
description: 将 Markdown 转换为 PDF 文档
triggers:
  - "convert.*markdown.*pdf"
  - "md.*pdf"
  - "将.*md.*转为.*pdf"
  - "将.*markdown.*导出.*pdf"
category: to-pdf
priority: high
---

# Markdown 转 PDF 技能

## 功能说明

将 Markdown 文档转换为 PDF 文件，保留文档格式和结构。

## 支持的转换特性

- **标题**: 各级标题转换为带格式的标题
- **段落**: 保留段落间距
- **列表**: 有序和无序列表
- **代码块**: 带背景色的代码区域
- **链接和图片**: 保留超链接和图片引用
- **表格**: Markdown 表格格式

## 使用方法

```
请将 document.md 转换为 PDF
```

或者使用转换命令：
```
/convert document.md document.pdf
```

## 转换流程

1. Markdown → HTML (使用 markdown 库)
2. HTML → PDF (使用 weasyprint)

## 样式定制

生成的 PDF 使用默认样式：
- A4 纸张大小
- 自适应边距
- 默认字体
- 代码块带背景色

## 注意事项

1. **依赖库**: 需要 `weasyprint` 库
2. **中文支持**: 可能需要配置中文字体
3. **图片**: 图片必须是本地文件或可访问的 URL
4. **复杂格式**: 复杂的嵌套结构可能显示不完美

## 中文字体配置

如需正确显示中文，可能需要安装字体：
```bash
# Ubuntu/Debian
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei

# macOS
# 系统自带中文字体
```
