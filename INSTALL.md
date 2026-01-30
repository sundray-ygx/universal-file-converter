# Claude CLI 插件安装指南

本指南详细说明如何在 Claude CLI 中安装和使用 `universal-file-converter` 插件。

## 目录

1. [环境要求](#环境要求)
2. [安装方法](#安装方法)
3. [配置选项](#配置选项)
4. [使用示例](#使用示例)
5. [故障排除](#故障排除)

---

## 环境要求

### 系统要求

- **操作系统**: Linux、macOS、Windows (WSL)
- **Python**: 3.8 或更高版本
- **Claude Code**: 最新版本

### Python 环境

```bash
# 检查 Python 版本
python3 --version

# 如果未安装，请先安装 Python
# Ubuntu/Debian
sudo apt-get install python3 python3-pip

# macOS
brew install python3
```

---

## 安装方法

### 方法一：本地目录安装（推荐用于开发测试）

1. **准备插件目录**

```bash
# 假设插件在当前目录
cd /root/claude-workspace/universal-file-converter

# 安装 Python 依赖
bash install.sh
```

2. **使用 --plugin-dir 参数启动 Claude**

```bash
# 从插件目录启动
claude --plugin-dir /root/claude-workspace/universal-file-converter

# 或者使用相对路径
cd /root/claude-workspace/file_to_md
claude --plugin-dir ./universal-file-converter
```

### 方法二：复制到用户插件目录（推荐用于个人使用）

1. **复制插件到标准位置**

```bash
# 创建插件目录
mkdir -p ~/.claude/plugins

# 复制插件
cp -r /root/claude-workspace/universal-file-converter ~/.claude/plugins/

# 安装依赖
cd ~/.claude/plugins/universal-file-converter
bash install.sh
```

2. **Claude Code 会自动加载插件**

```bash
# 正常启动 Claude 即可
claude
```

### 方法三：项目级安装（推荐用于项目）

1. **在项目目录中创建 .claude 目录**

```bash
cd /path/to/your/project
mkdir -p .claude/plugins
```

2. **复制或链接插件**

```bash
# 复制
cp -r /root/claude-workspace/universal-file-converter .claude/plugins/

# 或者创建符号链接
ln -s /root/claude-workspace/universal-file-converter .claude/plugins/
```

3. **从项目目录启动 Claude**

```bash
cd /path/to/your/project
claude
```

### 方法四：Git 仓库安装（推荐用于团队分发）

1. **将插件推送到 Git 仓库**

```bash
cd /root/claude-workspace/universal-file-converter
git init
git add .
git commit -m "Initial commit of universal-file-converter plugin"
git remote add origin https://github.com/yourusername/universal-file-converter.git
git push -u origin main
```

2. **使用 Claude CLI 安装**

```bash
# 从 GitHub 安装
claude plugin install https://github.com/yourusername/universal-file-converter.git

# 或使用 SSH
claude plugin install git@github.com:yourusername/universal-file-converter.git
```

---

## 配置选项

### 插件设置

可以在以下位置配置插件：

**用户级设置** (`~/.claude/settings.json`):
```json
{
  "plugins": {
    "universal-file-converter": {
      "enabled": true,
      "quality_mode": "perfect",
      "auto_install": true
    }
  }
}
```

**项目级设置** (`项目目录/.claude/settings.json`):
```json
{
  "plugins": {
    "universal-file-converter": {
      "quality_mode": "standard"
    }
  }
}
```

### 环境变量

```bash
# 设置默认转换质量
export UNIVERSAL_CONVERTER_QUALITY=perfect

# 设置 Python 路径
export PYTHONPATH=/root/claude-workspace/universal-file-converter/scripts/python:$PYTHONPATH
```

---

## 使用示例

### 验证安装

启动 Claude 后，验证插件是否加载：

```
你: 我有哪些可用的插件？

Claude: 您已安装以下插件：
- universal-file-converter: 通用文件格式转换插件
```

### 基本转换

```
你: 请将 document.docx 转换为 Markdown

Claude: 好的，我将使用 universal-file-converter 插件来转换文件...
[执行转换]
转换完成！输出文件：document.md
```

### 使用命令

```
你: /convert data.xlsx data.md

Claude: 执行文件转换...
[转换结果]
```

### 批量转换

```
你: /batch-convert ./documents md --pattern "*.docx"

Claude: 批量转换文件...
找到 5 个文件
转换完成：5/5 成功
```

---

## 故障排除

### 问题：插件未被识别

**症状**：Claude 无法识别转换命令

**解决方案**：

1. 检查插件目录结构：
```bash
ls -la /path/to/universal-file-converter/.claude-plugin/
# 应该看到 plugin.json
```

2. 检查 plugin.json 格式：
```bash
cat /path/to/universal-file-converter/.claude-plugin/plugin.json
# 确保是有效的 JSON
```

3. 尝试使用绝对路径：
```bash
claude --plugin-dir /absolute/path/to/universal-file-converter
```

### 问题：Python 依赖缺失

**症状**：转换时提示缺少库

**解决方案**：

```bash
cd /path/to/universal-file-converter
pip3 install -r requirements.txt
```

### 问题：权限错误

**症状**：无法安装插件或运行脚本

**解决方案**：

```bash
# 给安装脚本添加执行权限
chmod +x install.sh

# 或使用 bash 直接运行
bash install.sh
```

### 问题：转换失败

**症状**：文件转换不成功

**解决方案**：

1. 检查输入文件是否存在
2. 确认文件格式支持
3. 尝试使用不同的质量模式
4. 查看详细错误信息

---

## 卸载

### 卸载插件

```bash
# 从用户插件目录删除
rm -rf ~/.claude/plugins/universal-file-converter

# 或从项目目录删除
rm -rf .claude/plugins/universal-file-converter
```

### 卸载 Python 依赖（可选）

```bash
pip3 uninstall -y mammoth openpyxl python-pptx pypdf pdfplumber markdown beautifulsoup4 html2text pillow pandas weasyprint
```

---

## 更新

### 更新插件

如果是通过 Git 安装的：

```bash
cd ~/.claude/plugins/universal-file-converter
git pull
```

如果是手动复制的：

```bash
# 删除旧版本
rm -rf ~/.claude/plugins/universal-file-converter

# 复制新版本
cp -r /new/path/to/universal-file-converter ~/.claude/plugins/
```

### 更新依赖

```bash
cd ~/.claude/plugins/universal-file-converter
pip3 install --upgrade -r requirements.txt
```

---

## 获取帮助

如果遇到问题：

1. 查看 [README.md](README.md) 了解更多使用信息
2. 检查 [故障排除](#故障排除) 部分
3. 在 GitHub 上提交 Issue
4. 查看 Claude Code 官方文档：https://code.claude.com/docs

---

## 插件目录结构参考

```
universal-file-converter/
├── .claude-plugin/
│   └── plugin.json          ← 必需：插件配置
├── skills/                  ← 技能定义
│   ├── to-markdown/
│   │   ├── docx-to-md/
│   │   │   └── SKILL.md
│   │   └── ...
│   └── ...
├── commands/                ← 命令定义
│   ├── convert.md
│   └── batch-convert.md
├── scripts/
│   └── python/
│       ├── main.py
│       └── converters/
├── requirements.txt
├── install.sh
├── README.md
└── INSTALL.md               ← 本文件
```
