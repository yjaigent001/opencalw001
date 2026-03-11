@echo off
echo === 端口3000测试 ===
echo 测试地址: 192.168.31.230:3000
echo.

REM 测试端口3000
echo 正在测试端口3000...
telnet 192.168.31.230 3000 >nul 2>&1

if %errorlevel% equ 0 (
    echo [成功] 端口3000已开放
    echo 可以配置飞书事件订阅
    echo URL: http://192.168.31.230:3000/webhook/feishu
) else (
    echo [失败] 端口3000未开放
    echo.
    echo === 解决方案 ===
    echo 1. 检查AutoClaw是否运行在3000端口
    echo 2. 开放Windows防火墙端口3000:
    echo    netsh advfirewall firewall add rule name="AutoClaw Port 3000" dir=in action=allow protocol=TCP localport=3000
    echo 3. 或者使用其他端口，如8080
)

echo.
echo === 当前监听端口 ===
netstat -ano | findstr :3000
netstat -ano | findstr :8080

echo.
pause