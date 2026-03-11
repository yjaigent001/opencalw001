#!/usr/bin/env python3
"""
验证飞书凭证并生成配置指令
"""

import requests
import json
import sys

def verify_and_guide(app_id, app_secret):
    """验证凭证并生成配置指南"""
    print("🔐 验证飞书凭证...")
    print(f"App ID: {app_id}")
    print(f"App Secret: {'*' * len(app_secret)}")
    print("-" * 50)
    
    # 1. 测试API连接
    print("1. 测试API连接...")
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    headers = {"Content-Type": "application/json; charset=utf-8"}
    data = {"app_id": app_id, "app_secret": app_secret}
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)
        result = response.json()
        
        if result.get("code") == 0:
            token = result.get("tenant_access_token", "")
            print(f"   ✅ API连接成功!")
            print(f"   Token前20位: {token[:20]}...")
        else:
            print(f"   ❌ API连接失败: {result.get('msg')}")
            return False
            
    except Exception as e:
        print(f"   ❌ 请求异常: {str(e)}")
        return False
    
    # 2. 生成配置指南
    print("\n2. 生成飞书平台配置指南...")
    print("-" * 50)
    
    guide = f"""
    🎯 飞书机器人绑定配置指南
    
    ====== 第一步：登录飞书开放平台 ======
    1. 访问: https://open.feishu.cn/
    2. 使用企业管理员账号登录
    3. 找到你的应用: {app_id}
    
    ====== 第二步：配置权限 ======
    在"权限管理"页面，添加以下权限：
    
    🔹 联系人范围：
    ✅ 获取用户 user ID
    ✅ 获取用户邮箱  
    ✅ 获取用户手机号
    ✅ 获取用户组织架构信息
    
    🔹 消息与群组：
    ✅ 获取与发送单聊、群组消息
    ✅ 接收消息v1.0
    
    🔹 云文档：
    ✅ 获取与更新云文档数据
    ✅ 获取与上传文件
    
    ====== 第三步：配置事件订阅 ======
    1. 点击"事件订阅"
    2. 启用事件订阅
    3. 添加事件：
       ✅ im.message.receive_v1
       ✅ sheets.sheet_updated_v1
    
    ====== 第四步：发布应用 ======
    1. 点击"版本管理与发布"
    2. 创建1.0.0版本
    3. 申请发布
    4. 等待审核（企业自建应用通常立即生效）
    
    ====== 第五步：获取Webhook信息 ======
    发布后，在"事件订阅"页面：
    1. 复制 Verification Token
    2. 复制 Encrypt Key（如果有）
    3. 设置请求URL（需要公网服务器）
    
    ====== 第六步：测试连接 ======
    使用以下Python代码测试：
    
    ```python
    import requests
    
    # 你的凭证
    APP_ID = "{app_id}"
    APP_SECRET = "{app_secret}"
    
    # 获取token
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    data = {{"app_id": APP_ID, "app_secret": APP_SECRET}}
    response = requests.post(url, json=data)
    print("连接状态:", response.json())
    ```
    """
    
    print(guide)
    
    # 3. 生成配置文件
    print("\n3. 生成本地配置文件...")
    config = {
        "feishu_app_id": app_id,
        "feishu_app_secret": app_secret,
        "status": "verified",
        "next_steps": [
            "配置飞书平台权限",
            "启用事件订阅", 
            "发布应用",
            "设置Webhook"
        ]
    }
    
    with open("feishu_config_verified.json", "w", encoding="utf-8") as f:
        json.dump(config, f, indent=2, ensure_ascii=False)
    
    print(f"   ✅ 配置文件已保存: feishu_config_verified.json")
    return True

def main():
    """主函数"""
    print("🤖 飞书机器人绑定助手")
    print("=" * 60)
    
    # 获取凭证
    if len(sys.argv) == 3:
        app_id = sys.argv[1]
        app_secret = sys.argv[2]
    else:
        print("📝 请提供飞书凭证：")
        app_id = input("App ID: ").strip()
        app_secret = input("App Secret: ").strip()
    
    if not app_id or not app_secret:
        print("❌ 凭证不能为空")
        return
    
    # 验证并生成指南
    success = verify_and_guide(app_id, app_secret)
    
    if success:
        print("\n" + "=" * 60)
        print("🎉 验证成功！请按照上面的指南配置飞书平台。")
        print("💡 提示：配置过程中遇到问题，随时截图问我！")
    else:
        print("\n" + "=" * 60)
        print("❌ 验证失败，请检查凭证是否正确。")

if __name__ == "__main__":
    main()