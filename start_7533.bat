@echo off
chcp 65001 >nul
echo ================================================
echo        竹子股票助手  7533  启动脚本
echo ================================================
echo.

cd /d "C:\Users\19586\WorkBuddy\Claw\7533_bamboo_stock"

python --version >nul 2>&1
if errorlevel 1 (
    echo [错误] Python未找到
    pause
    exit /b 1
)

echo 正在检查依赖...
pip install -r requirements.txt -q

echo.
echo 启动服务 端口 8005 ...
python server.py
pause
