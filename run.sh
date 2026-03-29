#!/bin/bash
echo "正在启动AI象棋游戏..."
python3 main.py

if [ $? -ne 0 ]; then
    echo ""
    echo "启动失败！请确保已安装Python和依赖包"
    echo "运行以下命令安装依赖："
    echo "pip install -r requirements.txt"
fi
