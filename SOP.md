# 项目规范文档 (SOP)

## 1. 目录结构规范

```
project/
├── docs/                    # 项目文档
│   ├── 需求文档.md
│   └── 技术实现文档.md
├── src/                     # 源代码（可执行Python包）
│   ├── __init__.py
│   ├── main.py              # 应用入口
│   ├── vpn_manager.py       # VPN控制核心
│   ├── float_window.py      # 悬浮窗UI
│   └── config.py            # 配置管理
├── scripts/                 # 脚本
│   └── run.bat              # Windows启动脚本
├── tests/                   # 测试（预留）
├── README.md               # 项目说明
├── requirements.txt        # 依赖
├── .gitignore             # Git忽略配置
└── SOP.md                  # 本文档
```

## 2. 命名规范

### 2.1 文件命名

| 类型 | 规范 | 示例 |
|------|------|------|
| Python文件 | snake_case | `vpn_manager.py` |
| Markdown文件 | 中文或snake_case | `需求文档.md` |
| 配置文件 | snake_case | `config.json` |

### 2.2 Python命名

| 类型 | 规范 | 示例 |
|------|------|------|
| 模块/函数 | snake_case | `get_vpn_list()` |
| 类名 | PascalCase | `FloatWindow` |
| 常量 | UPPER_SNAKE_CASE | `DEFAULT_CONFIG` |
| 变量 | snake_case | `selected_vpn` |

## 3. 代码规范

### 3.1 缩进与格式

- 使用 4 空格缩进
- 行长度不超过 120 字符
- 函数之间空 2 行
- 类之间空 2 行

### 3.2 导入顺序

```python
# 标准库
import sys
import ctypes

# 第三方库（如有）
# from tkinter import xxx

# 本地导入
from vpn_manager import get_vpn_list
```

### 3.3 注释规范

- 公共函数/类添加 docstring
- 复杂逻辑添加行内注释
- 避免无意义的注释

### 3.4 错误处理

- 捕获具体异常
- 不吞掉异常
- 记录错误信息

## 4. Git规范

### 4.1 .gitignore

```
# Python
__pycache__/
*.py[cod]
*.egg-info/
.venv/

# IDE
.idea/
.vscode/

# 系统
.DS_Store
Thumbs.db

# 配置（运行时生成）
config.json
```

### 4.2 提交规范

```
<类型>: <描述>

类型: feat | fix | docs | style | refactor | test
```

## 5. 文档规范

### 5.1 README.md

包含：项目简介、功能特性、快速开始、项目结构

### 5.2 需求文档

包含：项目概述、功能需求、非功能需求、验收标准

### 5.3 技术实现文档

包含：技术栈、模块设计、核心实现、API说明

## 6. 配置规范

### 6.1 配置文件格式

使用 JSON 格式，存储在 src 目录下

### 6.2 敏感信息

不包含密码、密钥等敏感信息

## 7. 发布规范

- 版本号：Semantic Versioning (主.次.修订)
- 发布前测试所有功能
- 更新文档和版本号
