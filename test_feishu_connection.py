#!/usr/bin/env python3
"""
测试飞书连接
"""

import requests
import json

def test_feishu_connection(app_id, app_secret):
    """测试飞书API连接"""
    print("🔍 测试飞书连接...")
    
    # 获取tenant_access_token
    url = "https://open.feishu.cn/open-apis/auth/v3/tenant_access_token/internal"
    headers = {"Content-Type": "application/json; charset=utf-8"}
    data = {
        "app_id": app_id,
        "app_secret": app_secret
    }
    
    try:
        response = requests.post(url, headers=headers, json=data, timeout=10)
        result = response.json()
        
        if response.status_code == 200 and result.get("code") == 0:
            token = result.get("tenant_access_token", "")
            print(f"✅ 连接成功!")
            print(f"   Token: {token[:20]}...")
            print(f"   有效期: {result.get('expire', '未知')}秒")
            
            # 测试获取应用信息
            test_app_info(token)
            return True
        else:
            print(f"❌ 连接失败:")
            print(f"   错误码: {result.get('code')}")
            print(f"   错误信息: {result.get('msg')}")
            return False
            
    except Exception as e:
        print(f"❌ 请求异常: {str(e)}")
        return False

def test_app_info(token):
    """测试获取应用信息"""
    print("\n📊 获取应用信息...")
    
    url = "https://open.feishu.cn/open-apis/application/v3/applications/me"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json; charset=utf-8"
    }
    
    try:
        response = requests.get(url, headers=headers, timeout=10)
        result = response.json()
        
        if result.get("code") == 0:
            app_info = result.get("data", {}).get("app", {})
            print(f"✅ 应用信息:")
            print(f"   应用名称: {app_info.get('name', '未知')}")
            print(f"   应用描述: {app_info.get('description', '未知')}")
            print(f"   创建时间: {app_info.get('create_time', '未知')}")
        else:
            print(f"⚠️ 获取应用信息失败: {result.get('msg')}")
            
    except Exception as e:
        print(f"⚠️ 获取应用信息异常: {str(e)}")

def main():
    print("=" * 50)
    print("飞书机器人连接测试")
    print("=" * 50)
    
    # 从用户输入获取凭证
    app_id = input("请输入 App ID: ").strip()
    app_secret = input("请输入 App Secret: ").strip()
    
    if not app_id or not app_secret:
        print("❌ 凭证不能为空")
        return
    
    print(f"\n📝 测试凭证:")
    print(f"   App ID: {app_id}")
    print(f"   App Secret: {'*' * len(app_secret)}")
    
    # 测试连接
    success = test_feishu_connection(app_id, app_secret)
    
    if success:
        print("\n🎉 测试完成！凭证有效，可以继续配置。")
    else:
        print("\n❌ 测试失败！请检查凭证是否正确。")

if __name__ == "__main__":
    main()