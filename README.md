# Universal File Converter

通用文件格式转换插件，支持 DOCX、XLSX、PPTX、PDF、HTML、Markdown 之间的双向转换。

## 功能特性

### 支持的格式转换

| 源格式 | 目标格式 |
| ------ | -------- |
| DOCX | Markdown, HTML, PDF, PPTX |
| XLSX | Markdown, HTML, PDF |
| PPTX | Markdown, HTML, PDF |
| PDF | Markdown, HTML, DOCX, PPTX |
| HTML | Markdown, DOCX |
| Markdown | HTML, PDF, DOCX, PPTX, XLSX |
| CSV | XLSX |

### 转换模式

- **完美模式**: 使用高质量库（如 pdfplumber、mammoth）获得最佳转换效果
- **标准模式**: 使用标准库（如 pypdf），转换速度更快

## 安装

### 方法一：本地安装（用于测试）

```bash
# 克隆或下载插件
cd universal-file-converter

# 安装依赖
bash install.sh

# 在 Claude Code 中使用
claude --plugin-dir ./universal-file-converter
```

### 方法二：复制到插件目录

```bash
# 创建插件目录
mkdir -p ~/.claude/plugins

# 复制插件
cp -r universal-file-converter ~/.claude/plugins/

# Claude Code 会自动加载插件
```

### 方法三：通过 Git 安装（推荐）

```bash
# 如果插件托管在 Git 仓库中
claude plugin install https://github.com/yourusername/universal-file-converter.git
```

### 系统依赖

某些转换功能需要系统级依赖：

**Ubuntu/Debian:**
```bash
sudo apt-get update
sudo apt-get install python3 python3-pip
sudo apt-get install libcairo2-dev libpango-1.0-0 libpangocairo-1.0-0
```

**macOS:**
```bash
brew install python3
brew install cairo pango
```

## 使用方法

### 自然语言方式

直接与 Claude 对话，使用自然语言描述转换需求：

```
请将 document.docx 转换为 Markdown 格式
```

```
帮我把 data.xlsx 表格转换为 Markdown
```

```
将 presentation.pdf 转换为 PowerPoint 演示文稿
```

### 命令方式

#### 转换单个文件

```
/convert document.docx document.md
```

#### 批量转换

```
/batch-convert ./documents md --pattern "*.docx"
```

#### 指定质量模式

```
/convert report.pdf report.md --quality perfect
```

## 技能列表

### 转换为 Markdown

- `docx-to-markdown`: DOCX → Markdown
- `xlsx-to-markdown`: XLSX → Markdown 表格
- `pptx-to-markdown`: PPTX → Markdown
- `pdf-to-markdown`: PDF → Markdown
- `html-to-markdown`: HTML → Markdown

### 转换为 PowerPoint

- `md-to-pptx`: Markdown → PPTX
- `docx-to-pptx`: DOCX → PPTX
- `pdf-to-pptx`: PDF → PPTX

### 转换为 Word

- `md-to-docx`: Markdown → DOCX
- `html-to-docx`: HTML → DOCX
- `pdf-to-docx`: PDF → DOCX

### 转换为 PDF

- `md-to-pdf`: Markdown → PDF
- `docx-to-pdf`: DOCX → PDF
- `xlsx-to-pdf`: XLSX → PDF
- `pptx-to-pdf`: PPTX → PDF
- `png-to-pdf`: 图片 → PDF

### 转换为 Excel

- `md-to-xlsx`: Markdown 表格 → XLSX
- `csv-to-xlsx`: CSV → XLSX

## 项目结构

```
universal-file-converter/
├── .claude-plugin/
│   └── plugin.json          # 插件配置文件
├── skills/                  # 技能定义
│   ├── to-markdown/        # 转换为 Markdown 的技能
│   ├── to-pptx/            # 转换为 PPTX 的技能
│   ├── to-docx/            # 转换为 DOCX 的技能
│   ├── to-pdf/             # 转换为 PDF 的技能
│   └── to-xlsx/            # 转换为 XLSX 的技能
├── commands/                # 命令定义
│   ├── convert.md          # 转换命令
│   └── batch-convert.md    # 批量转换命令
├── scripts/
│   └── python/
│       ├── main.py         # 主入口
│       └── converters/     # 转换器模块
│           ├── base.py
│           ├── docx_converter.py
│           ├── xlsx_converter.py
│           ├── pptx_converter.py
│           ├── pdf_converter.py
│           ├── markdown_converter.py
│           └── html_converter.py
├── requirements.txt         # Python 依赖
├── install.sh              # 安装脚本
└── README.md               # 本文件
```

## Python 依赖

主要依赖库：

- `mammoth`: DOCX 转换
- `openpyxl`: XLSX 转换
- `python-pptx`: PPTX 转换
- `pypdf`: 标准 PDF 转换
- `pdfplumber`: 完美模式 PDF 转换
- `markdown`: Markdown 处理
- `beautifulsoup4`: HTML 解析
- `html2text`: HTML 转 Markdown
- `weasyprint`: HTML 转 PDF

完整依赖列表见 `requirements.txt`。

## 常见问题

### Q: PDF 转换效果不好怎么办？

A: 尝试使用完美模式：
```
/convert report.pdf report.md --quality perfect
```

完美模式使用 pdfplumber 库，能够更好地处理复杂布局和表格。

### Q: 转换后的 Markdown 格式不理想？

A: 某些转换需要手动调整。建议：
1. 先转换查看结果
2. 手动编辑 Markdown 进行优化
3. 再进行下一步转换

### Q: 扫描的 PDF 无法转换？

A: 扫描的 PDF 需要先使用 OCR 工具进行文字识别：
- Tesseract OCR
- Adobe Acrobat Pro
- ABBYY FineReader

### Q: 中文显示有问题？

A: 安装中文字体：

**Ubuntu/Debian:**
```bash
sudo apt-get install fonts-wqy-microhei fonts-wqy-zenhei
```

**macOS:**
系统自带中文字体，无需额外安装。

### Q: 如何批量转换文件？

A: 使用批量转换命令：
```
/batch-convert ./目录 md --pattern "*.docx"
```

## 开发

### 添加新的转换器

1. 在 `scripts/python/converters/` 中创建新的转换器类
2. 继承 `BaseConverter` 类
3. 实现必需的转换方法
4. 在 `main.py` 中注册新的转换器

### 添加新的技能

1. 在相应的 `skills/to-XXX/` 目录下创建技能文件夹
2. 创建 `SKILL.md` 文件
3. 在 `.claude-plugin/plugin.json` 中注册技能

## 许可证

MIT License

## 贡献

欢迎提交问题和拉取请求！

## 更新日志

### v1.0.0
- 初始版本
- 支持 DOCX、XLSX、PPTX、PDF、HTML、Markdown 之间的转换
- 完美模式和标准模式
- 批量转换功能
