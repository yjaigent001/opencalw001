Write-Host "=== 飞书机器人配置检�?===" -ForegroundColor Cyan
Write-Host ""

# 检查飞书插件是否存�?$feishuPath = "E:\autoclaw\AutoClaw\resources\gateway\openclaw\extensions\feishu"
if (Test-Path $feishuPath) {
    Write-Host "�?飞书插件已安�? -ForegroundColor Green
    Write-Host "   路径: $feishuPath"
} else {
    Write-Host "�?飞书插件未找�? -ForegroundColor Red
}

Write-Host ""

# 检查OpenClaw配置目录
$configPath = "E:\autoclaw\.openclaw"
if (Test-Path $configPath) {
    Write-Host "�?OpenClaw配置目录存在" -ForegroundColor Green
    Write-Host "   路径: $configPath"
    
    # 列出配置文件
    $configFiles = Get-ChildItem -Path $configPath -Recurse -File | Select-Object -First 10
    Write-Host "   配置文件:"
    foreach ($file in $configFiles) {
        Write-Host "     - $($file.Name)"
    }
} else {
    Write-Host "�?OpenClaw配置目录不存�? -ForegroundColor Red
}

Write-Host ""

# 检查环境变�?Write-Host "=== 环境变量检�?===" -ForegroundColor Cyan
$envVars = @("OPENCLAW_HOME", "OPENCLAW_USER_CONFIG", "OPENCLAW_SKILLS_DIR")
foreach ($var in $envVars) {
    $value = [Environment]::GetEnvironmentVariable($var, "User")
    if ($value) {
        Write-Host "�?$($var.PadRight(25)) = $value" -ForegroundColor Green
    } else {
        Write-Host "�?$($var.PadRight(25)) = (未设�?" -ForegroundColor Yellow
    }
}

Write-Host ""

# 常见问题诊断
Write-Host "=== 常见问题诊断 ===" -ForegroundColor Cyan
Write-Host "1. AutoClaw显示已配置但飞书后台未配置好的可能原�?" -ForegroundColor Yellow
Write-Host "   - 飞书应用未正确创建或配置" -ForegroundColor White
Write-Host "   - App ID �?App Secret 未正确填�? -ForegroundColor White
Write-Host "   - 权限范围(Scopes)未正确设�? -ForegroundColor White
Write-Host "   - 事件订阅URL未验�? -ForegroundColor White
Write-Host "   - 消息卡片回调URL未设�? -ForegroundColor White

Write-Host ""
Write-Host "2. 解决方案步骤:" -ForegroundColor Yellow
Write-Host "   a. 访问飞书开放平�? https://open.feishu.cn/" -ForegroundColor White
Write-Host "   b. 创建企业自建应用" -ForegroundColor White
Write-Host "   c. 获取 App ID �?App Secret" -ForegroundColor White
Write-Host "   d. 在AutoClaw中配置这些凭�? -ForegroundColor White
Write-Host "   e. 设置权限范围(至少需�? im:message, contact:user)" -ForegroundColor White
Write-Host "   f. 配置事件订阅和消息卡片回�? -ForegroundColor White

Write-Host ""
Write-Host "3. 需要从AutoClaw获取的信�?" -ForegroundColor Yellow
Write-Host "   - 事件订阅URL (通常: http://你的服务�?端口/webhook/feishu)" -ForegroundColor White
Write-Host "   - 加密密钥 (如果�?" -ForegroundColor White
Write-Host "   - 验证令牌" -ForegroundColor White

Write-Host ""
Write-Host "=== 检查完�?===" -ForegroundColor Cyan