---
name: convert
usage: /convert <输入文件> [输出文件] [选项]
description: 转换单个文件格式
examples:
  - /convert document.docx document.md
  - /convert data.xlsx data.md --quality perfect
  - /convert slides.md slides.pptx
---

# /convert - 文件格式转换命令

## 功能说明

转换单个文件从一种格式到另一种格式。

## 语法

```
/convert <输入文件> [输出文件] [选项]
```

## 参数

| 参数 | 说明 | 必需 |
| --- | --- | --- |
| 输入文件 | 要转换的源文件路径 | 是 |
| 输出文件 | 输出文件路径（可选，自动推断） | 否 |
| --format | 目标格式（如 md、pdf、docx） | 否 |
| --quality | 转换质量：standard 或 perfect | 否 |

## 选项

### --format <格式>

指定目标格式，而不需要指定完整输出路径。

```
/convert document.docx --format md
# 输出：document.md
```

### --quality <模式>

指定转换质量模式：
- `perfect`: 完美模式，使用最佳质量库（默认）
- `standard`: 标准模式，更快但质量稍低

```
/convert report.pdf report.md --quality perfect
```

## 支持的格式转换

### 输入格式

| 格式 | 扩展名 |
| --- | --- |
| DOCX | `.docx` |
| XLSX | `.xlsx` |
| PPTX | `.pptx` |
| PDF | `.pdf` |
| HTML | `.html`, `.htm` |
| Markdown | `.md`, `.markdown` |
| CSV | `.csv` |

### 输出格式

| 格式 | 扩展名 |
| --- | --- |
| Markdown | `.md` |
| HTML | `.html` |
| PDF | `.pdf` |
| DOCX | `.docx` |
| PPTX | `.pptx` |
| XLSX | `.xlsx` |

## 示例

### 基本转换

```
/convert document.docx document.md
```

### 自动推断输出格式

```
/convert data.xlsx --format md
# 自动生成 data.md
```

### 指定质量模式

```
/convert report.pdf report.md --quality perfect
```

### 批量处理（使用 /batch-convert）

```
/batch-convert ./documents md --pattern "*.docx"
```

## 注意事项

1. **输出路径**: 如果不指定输出文件，会根据输入文件名和目标格式自动生成
2. **覆盖警告**: 如果输出文件已存在，会被覆盖
3. **依赖库**: 某些转换需要特定的 Python 库
4. **完美模式**: 完美模式需要额外的库（如 pdfplumber）
