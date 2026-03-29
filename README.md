# AI象棋对战游戏

一个使用Python和Tkinter开发的中国象棋游戏，支持与AI对战�?

## 功能特�?

- 🎮 完整的中国象棋游戏规�?
- 🤖 AI对手（通过大模型API�?
- 🎨 图形化界面（Tkinter�?
- ⚙️ 可配置的API设置
- ↩️ 悔棋功能
- 🔄 重新开始游�?

## 项目结构

```
chessgame4ai/
├── main.py              # 主程序入�?
├── chess_engine.py      # 象棋引擎
├── chess_ai.py          # AI模块
├── config.py            # 配置管理
├── requirements.txt     # 依赖�?
└── config.json          # 配置文件（自动生成）
```

## 安装和运�?

### Windows
```bash
pip install -r requirements.txt
python main.py
```

或双�?`run.bat`

### Linux/Mac
```bash
pip install -r requirements.txt
python3 main.py
```

或运�?`bash run.sh`

## 使用说明

### 游戏规则

- **红方先手**：玩家控制红�?
- **黑方AI**：AI自动控制黑方
- **棋子移动**：点击选中棋子，再点击目标位置移动

### 配置AI

1. 在右�?AI设置"面板中填入：
   - **API Key**：你的大模型API密钥
   - **API URL**：大模型API的请求地址

2. 点击"保存设置"按钮

3. 配置会自动保存到 `config.json`

### 支持的大模型

- OpenAI GPT系列
- 其他兼容OpenAI API格式的大模型

## 棋子规则

| 棋子 | 红方 | 黑方 | 数量 | 规则 |
|------|------|------|------|------|
| �?| �?| �?| 2 | 直线移动 |
| �?| �?| �?| 2 | 日字移动 |
| �?| �?| �?| 2 | 斜线移动，不过河 |
| �?| �?| �?| 2 | 宫内斜线移动 |
| �?| �?| �?| 1 | 宫内移动 |
| �?| �?| �?| 2 | 直线移动，隔子吃�?|
| �?| �?| �?| 5 | 前进，过河后可横�?|

## 游戏控制

- **重新开�?*：开始新游戏
- **悔棋**：撤销最后两�?

## 技术栈

- Python 3.7+
- Tkinter（GUI�?
- Requests（HTTP请求�?
- JSON（配置）

## 注意事项

1. 需要有效的大模型API密钥和URL
2. 需要网络连接调用AI
3. AI响应时间取决于网络和模型性能

## Version

Current version: v0.1.0

