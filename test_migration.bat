@echo off
echo 测试OpenClaw迁移状态
echo ===========================
echo.

echo 1. 检查环境变量：
echo OPENCLAW_HOME=%OPENCLAW_HOME%
echo OPENCLAW_USER_CONFIG=%OPENCLAW_USER_CONFIG%
echo OPENCLAW_SKILLS_DIR=%OPENCLAW_SKILLS_DIR%
echo.

echo 2. 检查目录是否存在：
if exist "%OPENCLAW_USER_CONFIG%" (
    echo [✓] 配置目录: %OPENCLAW_USER_CONFIG%
) else (
    echo [✗] 配置目录不存在
)

if exist "%OPENCLAW_SKILLS_DIR%" (
    echo [✓] Skills目录: %OPENCLAW_SKILLS_DIR%
) else (
    echo [✗] Skills目录不存在
)

echo.
echo 3. 检查数据迁移：
if exist "%OPENCLAW_USER_CONFIG%\workspace\AGENTS.md" (
    echo [✓] 配置文件已迁移
) else (
    echo [✗] 配置文件未迁移
)

echo.
echo 4. 建议操作：
echo 重启计算机使环境变量生效
echo 或重新启动OpenClaw应用程序
echo.
echo ===========================
pause