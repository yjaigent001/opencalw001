# OpenClaw 配置迁移到E盘指南

由于C盘空间不足，需要将OpenClaw的配置和skills目录迁移到E盘。

## 当前情况
- 默认配置路径：`C:\Users\你的用户名\.openclaw`
- 目标配置路径：`E:\aotoclaw\.openclaw`
- Skills目录：`E:\aotoclaw\.agents\skills`

## 解决方案

### 方案1：使用启动脚本（推荐）
运行 `start_openclaw_e_drive.bat` 脚本，它会：
1. 设置必要的环境变量
2. 创建所需的目录结构
3. 启动OpenClaw

### 方案2：修改系统环境变量（永久生效）
1. 按 `Win + R`，输入 `sysdm.cpl`，回车
2. 点击"高级"选项卡，点击"环境变量"
3. 在"用户变量"或"系统变量"中添加：
   - `OPENCLAW_HOME` = `E:\aotoclaw`
   - `OPENCLAW_USER_CONFIG` = `E:\aotoclaw\.openclaw`
   - `OPENCLAW_SKILLS_DIR` = `E:\aotoclaw\.agents\skills`
4. 重启计算机使环境变量生效

### 方案3：修改OpenClaw快捷方式
1. 右键点击OpenClaw快捷方式，选择"属性"
2. 在"快捷方式"选项卡，点击"高级"
3. 在"环境变量"中添加：
   ```
   OPENCLAW_HOME=E:\aotoclaw
   OPENCLAW_USER_CONFIG=E:\aotoclaw\.openclaw
   OPENCLAW_SKILLS_DIR=E:\aotoclaw\.agents\skills
   ```

## 数据迁移
如果C盘已有OpenClaw数据，需要手动复制：
1. 复制 `C:\Users\你的用户名\.openclaw` 到 `E:\aotoclaw\.openclaw`
2. 复制 `C:\Users\你的用户名\.openclaw\skills` 到 `E:\aotoclaw\.agents\skills`

## 验证配置
运行以下命令检查配置是否生效：
```bash
echo %OPENCLAW_HOME%
echo %OPENCLAW_USER_CONFIG%
```

## 故障排除
1. **OpenClaw找不到配置**：确保环境变量已正确设置
2. **Skills不显示**：检查 `OPENCLAW_SKILLS_DIR` 路径是否正确
3. **权限问题**：以管理员身份运行脚本或修改注册表

## 重要提示
- 修改环境变量后需要重启OpenClaw
- 确保E盘有足够的空间
- 定期备份E盘的配置数据