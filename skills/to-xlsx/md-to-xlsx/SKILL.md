---
name: md-to-xlsx
description: 将 Markdown 表格转换为 Excel
triggers:
  - "convert.*markdown.*xlsx"
  - "md.*excel"
  - "将.*md.*表格.*转为.*excel"
category: to-xlsx
priority: medium
---

# Markdown 转 XLSX 技能

## 功能说明

将 Markdown 中的表格转换为 Excel (.xlsx) 工作簿。

## 使用方法

```
请将 tables.md 转换为 Excel
```

或者使用转换命令：
```
/convert tables.md tables.xlsx
```

## Markdown 表格格式

```markdown
| 列1 | 列2 | 列3 |
| --- | --- | --- |
| 数据1 | 数据2 | 数据3 |
| 数据4 | 数据5 | 数据6 |
```

## 转换规则

- 每个表格会创建一个工作表
- 第一行作为表头
- 分隔行 `| --- |` 会被忽略
- 空单元格保留为空白

## 注意事项

1. **仅转换表格**: 只有 Markdown 表格会被转换
2. **标题分离**: `##` 标题可以作为新工作表的名称
3. **多表格**: 一个 Markdown 文件中的多个表格会转换为多个工作表

## 示例

输入 Markdown：
```markdown
## 销售数据

| 产品 | 数量 | 金额 |
| --- | --- | --- |
| A | 100 | 1000 |
| B | 200 | 2000 |

## 库存数据

| 商品 | 库存 |
| --- | --- |
| X | 50 |
| Y | 30 |
```

输出 Excel：
- 工作表1: "销售数据"
- 工作表2: "库存数据"
