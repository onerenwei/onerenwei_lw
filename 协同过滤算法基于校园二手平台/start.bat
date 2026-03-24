@echo off
echo 校园二手交易平台启动脚本
echo ===============================
echo.

echo 1. 检查Python环境...
python --version
if %errorlevel% neq 0 (
    echo 错误: 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo.
echo 2. 激活虚拟环境...
call venv\Scripts\activate

echo.
echo 3. 执行数据库迁移...
python manage.py makemigrations
python manage.py migrate

echo.
echo 4. 启动开发服务器...
echo 访问地址: http://127.0.0.1:8000/
echo 按 Ctrl+C 停止服务器
echo.

python manage.py runserver

pause