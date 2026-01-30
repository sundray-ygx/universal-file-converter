---
name: md-to-docx
description: 将 Markdown 转换为 Word 文档
triggers:
  - "convert.*markdown.*docx"
  - "md.*word"
  - "将.*md.*转为.*word"
  - "将.*markdown.*转为.*docx"
category: to-docx
priority: high
---

# Markdown 转 DOCX 技能

## 功能说明

将 Markdown 文档转换为 Microsoft Word (.docx) 格式，保留文档结构和基本格式。

## 支持的转换特性

- **标题**: `#`、`##`、`###` 转换为 Word 标题样式
- **段落**: 空行分隔的段落
- **列表**: 无序列表 (`-`) 和有序列表 (`1.`)
- **文本格式**: 粗体 (`**text**`)、斜体 (`_text_`)
- **表格**: Markdown 表格转换为 Word 表格

## 使用方法

```
请将 document.md 转换为 Word 文档
```

或者使用转换命令：
```
/convert document.md document.docx
```

## Markdown 语法支持

### 标题

```markdown
# 一级标题 → Word 标题 1
## 二级标题 → Word 标题 2
### 三级标题 → Word 标题 3
```

### 列表

```markdown
- 无序列表项 1
- 无序列表项 2

1. 有序列表项 1
2. 有序列表项 2
```

### 文本格式

```markdown
这是 **粗体文本**
这是 _斜体文本_
```

### 表格

```markdown
| 列1 | 列2 | 列3 |
| --- | --- | --- |
| 数据1 | 数据2 | 数据3 |
```

## 注意事项

1. **代码块**: 代码块会作为普通段落处理，不保留代码格式
2. **图片**: Markdown 图片语法不会嵌入实际图片
3. **链接**: 链接会转换为纯文本
4. **引用**: 引用块 (`>`) 没有特殊样式
5. **样式限制**: 生成的 Word 文档使用默认样式

## 需要的库

- `python-docx`: 用于创建 Word 文档
