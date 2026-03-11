@echo off
echo 🚀 飞书集成环境设置
echo ========================================

REM 检查Python
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ 未找到Python，请先安装Python 3.8+
    pause
    exit /b 1
)

echo ✅ Python已安装

REM 创建虚拟环境
if not exist "venv" (
    echo 📦 创建虚拟环境...
    python -m venv venv
)

REM 激活虚拟环境
echo 🔧 激活虚拟环境...
call venv\Scripts\activate.bat

REM 安装依赖
echo 📦 安装依赖包...
pip install -r requirements.txt

REM 复制环境变量文件
if not exist ".env" (
    echo 📄 创建环境变量文件...
    copy .env.example .env
    echo ⚠️ 请编辑 .env 文件，填写你的飞书凭证
)

echo ✅ 环境设置完成！
echo.
echo 📝 下一步：
echo 1. 编辑 .env 文件，填写飞书凭证
echo 2. 运行: python feishu_integration.py
echo 3. 或运行: python webhook_server.py
echo.
pause