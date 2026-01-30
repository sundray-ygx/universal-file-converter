---
name: xlsx-to-markdown
description: 将 Excel (.xlsx) 文件转换为 Markdown 表格
triggers:
  - "convert.*xlsx.*markdown"
  - "convert.*excel.*md"
  - "xlsx.*table"
  - "将.*excel.*转为.*markdown"
  - "将.*xlsx.*转为.*md"
category: to-markdown
priority: high
---

# XLSX 转 Markdown 技能

## 功能说明

将 Excel (.xlsx) 工作簿转换为 Markdown 格式，每个工作表转换为单独的 Markdown 表格。

## 支持的转换特性

- **多工作表**: 自动遍历所有工作表
- **表格格式**: 将单元格数据转换为 Markdown 表格语法
- **标题行**: 第一行作为表头
- **空单元格**: 保留空白单元格结构
- **数据类型**: 保持文本、数字等原始格式

## 使用方法

```
请将 data.xlsx 转换为 Markdown 表格
```

或者使用转换命令：
```
/convert data.xlsx data.md
```

## 实现细节

该技能使用 `openpyxl` 库读取 Excel 文件，自动检测数据范围并转换为标准 Markdown 表格格式。

## 输出格式

```markdown
## Sheet1

| 列1 | 列2 | 列3 |
| --- | --- | --- |
| 数据1 | 数据2 | 数据3 |
| 数据4 | 数据5 | 数据6 |

## Sheet2

| 列A | 列B |
| --- | --- |
| 值A | 值B |
```

## 注意事项

1. 合并单元格会被拆分，重复显示内容
2. 公式计算结果会被保留，但公式本身不会
3. 图表和图形无法转换
4. 大型文件可能需要较长处理时间
