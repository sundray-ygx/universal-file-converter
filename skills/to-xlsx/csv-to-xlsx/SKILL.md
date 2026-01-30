---
name: csv-to-xlsx
description: 将 CSV 文件转换为 Excel
triggers:
  - "convert.*csv.*xlsx"
  - "csv.*excel"
  - "将.*csv.*转为.*excel"
category: to-xlsx
priority: high
---

# CSV 转 XLSX 技能

## 功能说明

将 CSV (逗号分隔值) 文件转换为 Excel (.xlsx) 工作簿。

## 使用方法

```
请将 data.csv 转换为 Excel
```

或者使用转换命令：
```
/convert data.csv data.xlsx
```

## 转换规则

- CSV 第一行作为 Excel 表头
- 每行 CSV 数据作为 Excel 的一行
- 逗号分隔的值作为单元格
- 默认使用逗号作为分隔符

## CSV 格式示例

```csv
姓名,年龄,城市
张三,25,北京
李四,30,上海
王五,28,广州
```

## 注意事项

1. **编码**: 默认使用 UTF-8 编码
2. **分隔符**: 默认使用逗号，不支持自定义分隔符
3. **引号**: CSV 中的引号会被保留
4. **单工作表**: 每个 CSV 文件创建一个工作表

## 扩展功能

如需处理特殊的 CSV 格式（如分号分隔），可以先转换 CSV 格式再使用本技能。
