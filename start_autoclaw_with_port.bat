@echo off
echo ============================================
echo AutoClaw启动脚本 - 配置端口3000
echo ============================================
echo.

REM 设置环境变量（如果AutoClaw支持）
set PORT=3000
set OPENCLAW_PORT=3000
set GATEWAY_PORT=3000

echo 环境变量已设置：
echo PORT=%PORT%
echo OPENCLAW_PORT=%OPENCLAW_PORT%
echo GATEWAY_PORT=%GATEWAY_PORT%
echo.

REM 检查端口是否被占用
echo 检查端口3000状态...
netstat -ano | findstr :3000 >nul
if %errorlevel% equ 0 (
    echo [警告] 端口3000已被占用
    echo 正在查找占用进程...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000 ^| findstr LISTENING') do (
        echo 进程PID: %%a
        tasklist /FI "PID eq %%a"
    )
) else (
    echo [OK] 端口3000可用
)

echo.
echo ============================================
echo 飞书配置信息：
echo.
echo 事件订阅URL: http://192.168.31.230:3000/webhook/feishu
echo 验证令牌: Kp8Lm3nR9sT2vX5yZ7wA1bC4eF6gH8jM
echo 加密密钥: aB3cD5eF7gH9iJ1kL3mN5oP7qR9sT2uV4wX6yZ8aB0cD2eF4gH6
echo.
echo ============================================
echo 操作步骤：
echo 1. 使用此脚本启动AutoClaw
echo 2. 在飞书平台配置事件订阅
echo 3. 在AutoClaw中配置飞书插件
echo ============================================
echo.
pause