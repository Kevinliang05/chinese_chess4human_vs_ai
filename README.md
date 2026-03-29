# chinese_chess4human_vs_ai

一个基于 Python + Tkinter 的中国象棋（Human vs AI）项目。

## Version

Current version: `v0.1.0`

## 项目简介

本项目实现了人机对战中国象棋。玩家执红先行，AI 执黑自动应对。项目适合用于体验象棋对战、学习棋类规则实现，以及练习大模型 API 接入。

## 功能特点

- 完整棋盘与棋子显示（Tkinter GUI）
- 合法走子校验
- 将军/将死判定
- AI 自动走黑方
- 支持悔棋与重新开始
- AI 配置可在设置页保存到本地 `config.json`

## 运行环境

- Python 3.7+
- 依赖见 `requirements.txt`

## 快速开始

```bash
pip install -r requirements.txt
python main.py
```

Windows 也可直接运行 `run.bat`，Linux/macOS 可运行 `bash run.sh`。

## AI 配置（必须）

使用 AI 功能前，用户必须自行配置：

- `api_key`
- `api_url`（base_url 地址）

当前默认使用阿里百炼兼容接口，默认模型为：`qwen-max`。

提示：未正确配置 `api_key` 和 `api_url` 时，AI 无法正常调用。

## 项目结构

```text
chessgame4ai/
├── main.py
├── chess_engine.py
├── chess_ai.py
├── config.py
├── requirements.txt
├── run.bat
├── run.sh
└── README.md
```

## 注意事项

- `config.json` 可能包含敏感信息（如 API Key），请勿上传到公开仓库。
- 建议将 `__pycache__/`、`*.pyc`、`config.json` 加入 `.gitignore`。
