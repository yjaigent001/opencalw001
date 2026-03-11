@echo off
echo ============================================
echo OpenClaw配置迁移工具 - 从C盘迁移到E�?echo ============================================
echo.

REM 检查当前用�?echo 当前用户: %USERNAME%
echo.

REM 1. 检查C盘上的OpenClaw配置
set C_OPENCLAW_PATH=C:\Users\%USERNAME%\.openclaw
set E_OPENCLAW_PATH=E:\autoclaw\.openclaw

echo [1/4] 检查C盘配置目�?..
if exist "%C_OPENCLAW_PATH%" (
    echo 找到C盘配置目�? %C_OPENCLAW_PATH%
    dir "%C_OPENCLAW_PATH%"
) else (
    echo C盘配置目录不存在: %C_OPENCLAW_PATH%
)

echo.

REM 2. 检查E盘配置目�?echo [2/4] 检查E盘配置目�?..
if exist "%E_OPENCLAW_PATH%" (
    echo E盘配置目录已存在: %E_OPENCLAW_PATH%
    dir "%E_OPENCLAW_PATH%"
) else (
    echo 创建E盘配置目�?..
    mkdir "%E_OPENCLAW_PATH%"
)

echo.

REM 3. 创建环境变量设置脚本
echo [3/4] 创建环境变量设置脚本...
(
echo @echo off
echo REM OpenClaw环境变量配置 - 使用E盘路�?echo set OPENCLAW_HOME=E:\autoclaw
echo set OPENCLAW_WORKSPACE=E:\autoclaw
echo set OPENCLAW_USER_CONFIG=E:\autoclaw\.openclaw
echo set OPENCLAW_SKILLS_DIR=E:\autoclaw\.agents\skills
echo.
echo echo OpenClaw已配置为使用E盘路�?echo echo 配置目录: %%OPENCLAW_USER_CONFIG%%
echo echo Skills目录: %%OPENCLAW_SKILLS_DIR%%
) > "E:\autoclaw\openclaw_env.bat"

echo 已创建环境变量脚�? E:\autoclaw\openclaw_env.bat

echo.

REM 4. 创建系统环境变量注册表项
echo [4/4] 创建注册表项（可选）...
echo 注意：这需要管理员权限
echo.
echo 要设置系统环境变量，请以管理员身份运行以下命令：
echo.
echo reg add "HKCU\Environment" /v OPENCLAW_HOME /t REG_SZ /d "E:\autoclaw" /f
echo reg add "HKCU\Environment" /v OPENCLAW_USER_CONFIG /t REG_SZ /d "E:\autoclaw\.openclaw" /f
echo.

echo ============================================
echo 迁移完成�?echo ============================================
echo.
echo 使用方法�?echo 1. 每次启动OpenClaw前，运行: E:\autoclaw\openclaw_env.bat
echo 2. 或者将上述环境变量添加到系统环境变量中
echo 3. 或者修改OpenClaw启动快捷方式，添加环境变�?echo.
echo 重要：如果C盘有现有数据，请手动复制到E�?echo C盘配�? %C_OPENCLAW_PATH%
echo E盘配�? %E_OPENCLAW_PATH%
echo.
pause