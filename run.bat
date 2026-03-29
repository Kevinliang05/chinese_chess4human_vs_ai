@echo off
REM 象棋游戏启动脚本

echo 正在启动AI象棋游戏...
python main.py

if errorlevel 1 (
    echo.
    echo 启动失败！请确保已安装Python和依赖包
    echo 运行以下命令安装依赖：
    echo pip install -r requirements.txt
    pause
)
