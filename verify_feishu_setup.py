#!/usr/bin/env python3
"""
飞书配置验证工具
"""

import json
import os

def generate_feishu_config():
    """生成飞书配置"""
    config = {
        "feishu_config": {
            "event_subscription": {
                "url": "http://192.168.31.230:3000/webhook/feishu",
                "verification_token": "Kp8Lm3nR9sT2vX5yZ7wA1bC4eF6gH8jM",
                "encryption_key": "aB3cD5eF7gH9iJ1kL3mN5oP7qR9sT2uV4wX6yZ8aB0cD2eF4gH6"
            },
            "required_permissions": [
                "im:message",
                "im:message.group_at_msg",
                "im:message.p2p_msg",
                "contact:user"
            ],
            "port_config": {
                "port": 3000,
                "status": "需要确认AutoClaw实际使用端口"
            }
        }
    }
    return config

def check_port_availability(port=3000):
    """检查端口可用性"""
    import socket
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(2)
        result = sock.connect_ex(('127.0.0.1', port))
        sock.close()
        
        if result == 0:
            return True, f"端口 {port} 已被占用"
        else:
            return False, f"端口 {port} 可用"
    except Exception as e:
        return None, f"检查错误: {e}"

def main():
    print("=" * 50)
    print("飞书机器人配置验证工具")
    print("=" * 50)
    
    # 生成配置
    config = generate_feishu_config()
    
    print("\n1. 飞书配置信息:")
    print(json.dumps(config["feishu_config"]["event_subscription"], indent=2, ensure_ascii=False))
    
    print("\n2. 必需权限:")
    for perm in config["feishu_config"]["required_permissions"]:
        print(f"   - {perm}")
    
    print("\n3. 端口检查:")
    available, message = check_port_availability()
    print(f"   {message}")
    
    print("\n4. 配置步骤:")
    steps = [
        "在飞书开放平台配置事件订阅",
        "添加必需权限",
        "在AutoClaw中配置飞书插件",
        "使用相同验证令牌和加密密钥",
        "测试机器人连接"
    ]
    
    for i, step in enumerate(steps, 1):
        print(f"   {i}. {step}")
    
    print("\n5. 验证方法:")
    print("   - 在飞书中@机器人发送消息")
    print("   - 检查AutoClaw日志")
    print("   - 确认消息能正常接收和回复")
    
    print("\n" + "=" * 50)
    print("配置完成!")
    print("=" * 50)

if __name__ == "__main__":
    main()