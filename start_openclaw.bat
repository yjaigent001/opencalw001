@echo off
chcp 65001 >nul
echo ============================================
echo OpenClaw启动脚本 - 使用E盘配�?echo ============================================
echo.

REM 设置OpenClaw环境变量
set OPENCLAW_HOME=E:\autoclaw
set OPENCLAW_WORKSPACE=E:\autoclaw
set OPENCLAW_USER_CONFIG=E:\autoclaw\.openclaw
set OPENCLAW_SKILLS_DIR=E:\autoclaw\.agents\skills

echo 环境变量已设置：
echo OPENCLAW_HOME=%OPENCLAW_HOME%
echo OPENCLAW_USER_CONFIG=%OPENCLAW_USER_CONFIG%
echo OPENCLAW_SKILLS_DIR=%OPENCLAW_SKILLS_DIR%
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

REM 检查当前配�?echo 当前配置状态：
echo 1. E�?openclaw目录: 
if exist "%OPENCLAW_USER_CONFIG%" (
    echo   [✓] 已存�?    dir "%OPENCLAW_USER_CONFIG%"
) else (
    echo   [✗] 不存�?)

echo.
echo 2. Skills目录:
if exist "%OPENCLAW_SKILLS_DIR%" (
    echo   [✓] 已存�?    dir "%OPENCLAW_SKILLS_DIR%"
) else (
    echo   [✗] 不存�?)

echo.
echo ============================================
echo 迁移状态检查：
echo.

REM 检查C盘原始目�?set C_USER_CONFIG=%USERPROFILE%\.openclaw
echo 检查C盘原始配�? %C_USER_CONFIG%
if exist "%C_USER_CONFIG%" (
    echo  [!] C盘仍有配置，建议迁移
    echo  运行: xcopy "%C_USER_CONFIG%" "%OPENCLAW_USER_CONFIG%" /E /I /H /Y
) else (
    echo  [✓] C盘无配置
)

echo.
echo ============================================
echo 使用方法�?echo 1. 运行此脚本设置环境变�?echo 2. 然后启动OpenClaw
echo 3. 新配置将保存到E�?echo ============================================
echo.
pause