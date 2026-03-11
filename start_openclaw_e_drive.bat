@echo off
echo ============================================
echo OpenClaw启动脚本 - 使用E盘配�?echo ============================================
echo.

REM 设置OpenClaw环境变量
set OPENCLAW_HOME=E:\autoclaw
set OPENCLAW_WORKSPACE=E:\autoclaw
set OPENCLAW_USER_CONFIG=E:\autoclaw\.openclaw
set OPENCLAW_SKILLS_DIR=E:\autoclaw\.agents\skills

REM 设置用户主目录环境变量（影响默认配置路径�?set USERPROFILE=E:\autoclaw
set HOMEDRIVE=E:
set HOMEPATH=\autoclaw

echo 环境变量已设置：
echo OPENCLAW_HOME=%OPENCLAW_HOME%
echo OPENCLAW_USER_CONFIG=%OPENCLAW_USER_CONFIG%
echo OPENCLAW_SKILLS_DIR=%OPENCLAW_SKILLS_DIR%
echo USERPROFILE=%USERPROFILE%
echo.

REM 检查目录是否存�?echo 检查目录结�?..
if not exist "%OPENCLAW_USER_CONFIG%" (
    echo 创建配置目录: %OPENCLAW_USER_CONFIG%
    mkdir "%OPENCLAW_USER_CONFIG%"
)

if not exist "%OPENCLAW_SKILLS_DIR%" (
    echo 创建skills目录: %OPENCLAW_SKILLS_DIR%
    mkdir "%OPENCLAW_SKILLS_DIR%"
)

echo.
echo 目录结构�?dir "%OPENCLAW_HOME%"
echo.

REM 启动OpenClaw（如果已安装�?echo 启动OpenClaw...
echo 注意：如果OpenClaw命令未找到，请先安装或配置PATH
echo.

REM 尝试启动OpenClaw
if exist "E:\autoclaw\AutoClaw\AutoClaw.exe" (
    echo 找到AutoClaw.exe，正在启�?..
    start "" "E:\autoclaw\AutoClaw\AutoClaw.exe"
) else (
    echo 未找到AutoClaw.exe
    echo 请确保OpenClaw已正确安�?)

echo.
echo ============================================
echo 提示�?echo 1. 要永久生效，请将上述环境变量添加到系统环境变�?echo 2. 或者修改OpenClaw的快捷方式，添加这些环境变量
echo 3. 现有C盘数据需要手动复制到E�?echo ============================================
echo.
pause