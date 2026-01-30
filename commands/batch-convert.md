---
name: batch-convert
usage: /batch-convert <目录> <目标格式> [选项]
description: 批量转换目录中的多个文件
examples:
  - /batch-convert ./documents md
  - /batch-convert ./reports pdf --pattern "*.docx"
  - /batch-convert ./data xlsx --pattern "*.csv"
---

# /batch-convert - 批量文件格式转换命令

## 功能说明

批量转换指定目录中的多个文件到目标格式。

## 语法

```
/batch-convert <目录> <目标格式> [选项]
```

## 参数

| 参数 | 说明 | 必需 |
| --- | --- | --- |
| 目录 | 包含待转换文件的目录路径 | 是 |
| 目标格式 | 目标格式（如 md、pdf、docx） | 是 |
| --pattern | 文件匹配模式（默认：*） | 否 |
| --quality | 转换质量：standard 或 perfect | 否 |

## 选项

### --pattern <模式>

指定要匹配的文件模式。

```
/batch-convert ./documents md --pattern "*.docx"
```

支持的模式：
- `*`: 所有文件
- `*.docx`: 所有 DOCX 文件
- `*.pdf`: 所有 PDF 文件
- `report-*`: 以 "report-" 开头的文件

### --quality <模式>

指定转换质量模式：
- `perfect`: 完美模式（默认）
- `standard`: 标准模式

```
/batch-convert ./reports pdf --quality perfect
```

## 支持的目标格式

| 格式 | 说明 |
| --- | --- |
| md | Markdown |
| html | HTML |
| pdf | PDF |
| docx | Word 文档 |
| pptx | PowerPoint 演示文稿 |
| xlsx | Excel 工作簿 |

## 示例

### 转换目录中的所有文件

```
/batch-convert ./documents md
```

### 转换特定类型的文件

```
/batch-convert ./reports pdf --pattern "*.docx"
```

### 转换 CSV 文件为 Excel

```
/batch-convert ./csv_files xlsx --pattern "*.csv"
```

### 使用标准模式

```
/batch-convert ./large_files md --quality standard
```

## 输出

命令会显示：
- 找到的文件数量
- 成功转换的文件数量
- 每个文件的转换状态

```
Found 5 file(s) to convert
Converting 'file1.docx' to 'file1.md'...
Successfully converted to 'file1.md'
...
Converted 5/5 files successfully
```

## 注意事项

1. **输出位置**: 转换后的文件保存在原文件所在目录
2. **覆盖警告**: 如果输出文件已存在，会被覆盖
3. **跳过不支持**: 不支持的文件格式会被跳过
4. **错误处理**: 单个文件转换失败不会中断整个批处理
5. **大型目录**: 处理大量文件可能需要较长时间
