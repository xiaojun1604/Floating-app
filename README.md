# VPN 悬浮窗管理工具

Windows 桌面悬浮窗应用，用于快速查看和控制系统 VPN 连接状态。

## 功能特性

- 实时显示 VPN 连接状态
- 支持多 VPN 切换
- 一键连接/断开
- 开机自启
- 可拖动悬浮窗

## 项目结构

```
vpn-float-app/
├── docs/                    # 项目文档
│   ├── 需求文档.md
│   └── 技术实现文档.md
├── src/                     # 源代码
│   ├── __init__.py
│   ├── main.py              # 入口
│   ├── vpn_manager.py       # VPN控制核心
│   ├── float_window.py      # 悬浮窗UI
│   └── config.py            # 配置管理
├── scripts/                 # 脚本
│   └── run.bat
├── README.md
├── requirements.txt
└── SOP.md
```

## 快速开始

### 方式一：直接运行

```bash
cd src
python main.py
```

### 方式二：使用脚本

双击运行 `scripts\run.bat`

### 方式三：带管理员权限

```bash
# 在管理员权限的PowerShell中运行
cd src
python main.py
```

## 使用说明

| 操作 | 方法 |
|------|------|
| 切换VPN | 点击"连接/断开"按钮 |
| 选择VPN | 点击下拉框选择 |
| 移动窗口 | 左键拖动窗口 |
| 打开菜单 | 右键点击窗口 |
| 开机自启 | 右键菜单勾选"开机自启" |

## 环境要求

- Windows 10 及以上版本
- Python 3.8+
- 管理员权限（VPN控制需要）

## 技术栈

- Python 3.8+
- tkinter (GUI)
- rasdial (VPN控制)

## 许可证

MIT License
