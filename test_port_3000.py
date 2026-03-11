#!/usr/bin/env python3
"""
测试端口3000是否可用
"""

import socket
import sys

def test_port(host='192.168.31.230', port=3000):
    """测试指定端口是否开放"""
    try:
        # 创建socket对象
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(3)  # 3秒超时
        
        # 尝试连接
        result = sock.connect_ex((host, port))
        
        if result == 0:
            print(f"✅ 端口 {port} 已开放")
            print(f"   地址: {host}:{port}")
            return True
        else:
            print(f"❌ 端口 {port} 未开放")
            print(f"   错误代码: {result}")
            return False
            
    except socket.error as e:
        print(f"❌ 连接错误: {e}")
        return False
    finally:
        sock.close()

def check_firewall():
    """检查防火墙设置"""
    print("\n=== 防火墙检查 ===")
    print("如果端口3000未开放，请检查：")
    print("1. Windows防火墙设置")
    print("2. 路由器端口转发")
    print("3. 杀毒软件设置")

def main():
    print("=== 端口3000测试 ===")
    print(f"测试地址: 192.168.31.230:3000")
    print("-" * 40)
    
    # 测试端口
    if test_port():
        print("\n✅ 端口测试通过")
        print("可以配置飞书事件订阅")
        print(f"URL: http://192.168.31.230:3000/webhook/feishu")
    else:
        print("\n❌ 端口测试失败")
        check_firewall()
        
        print("\n=== 解决方案 ===")
        print("1. 在AutoClaw中确保服务运行在3000端口")
        print("2. 开放Windows防火墙端口3000")
        print("3. 或者使用其他可用端口")

if __name__ == "__main__":
    main()