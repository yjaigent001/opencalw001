#!/usr/bin/env python3
"""
简易飞书机器人 - 双向通信
"""

import requests
import json
import time
from typing import Dict, Optional
import threading

class SimpleFeishuBot:
    """简易飞书机器人"""
    
    def __init__(self, webhook_url: str):
        self.webhook_url = webhook_url
        self.running = False
        
    def send_message(self, text: str, at_users: list = None) -> bool:
        """发送消息到飞书群"""
        content = {"text": text}
        
        if at_users:
            # 添加@用户
            at_text = ""
            for user in at_users:
                at_text += f"<at user_id=\"{user}\"></at> "
            content["text"] = at_text + text
        
        data = {
            "msg_type": "text",
            "content": content
        }
        
        try:
            response = requests.post(
                self.webhook_url,
                headers={"Content-Type": "application/json"},
                json=data,
                timeout=10
            )
            
            if response.status_code == 200:
                result = response.json()
                return result.get("code") == 0
            return False
            
        except Exception as e:
            print(f"发送消息失败: {e}")
            return False
    
    def send_card_message(self, title: str, content: str, buttons: list = None) -> bool:
        """发送卡片消息"""
        elements = []
        
        # 添加文本内容
        elements.append({
            "tag": "div",
            "text": {
                "tag": "lark_md",
                "content": content
            }
        })
        
        # 添加按钮
        if buttons:
            for btn in buttons:
                elements.append({
                    "tag": "action",
                    "actions": [{
                        "tag": "button",
                        "text": {
                            "tag": "plain_text",
                            "content": btn.get("text", "按钮")
                        },
                        "type": btn.get("type", "default"),
                        "value": btn.get("value", "")
                    }]
                })
        
        data = {
            "msg_type": "interactive",
            "card": {
                "config": {
                    "wide_screen_mode": True
                },
                "header": {
                    "title": {
                        "tag": "plain_text",
                        "content": title
                    },
                    "template": "blue"
                },
                "elements": elements
            }
        }
        
        try:
            response = requests.post(
                self.webhook_url,
                headers={"Content-Type": "application/json"},
                json=data,
                timeout=10
            )
            return response.status_code == 200
        except Exception as e:
            print(f"发送卡片失败: {e}")
            return False
    
    def send_report(self, report_data: Dict, report_type: str = "daily") -> bool:
        """发送数据分析报告"""
        title = f"📊 {report_type.capitalize()} 数据分析报告"
        
        # 构建报告内容
        content = f"**报告时间**: {time.strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        if "error" in report_data:
            content += f"❌ **错误**: {report_data['error']}\n"
        else:
            content += f"**数据概览**:\n"
            content += f"- 记录数: {report_data.get('total_records', 0)} 条\n"
            content += f"- 分析列: {', '.join(report_data.get('columns', []))}\n\n"
            
            content += "**统计摘要**:\n"
            for col, stats in report_data.get("summary", {}).items():
                content += f"**{col}**:\n"
                content += f"  - 总和: {stats.get('sum', 0):,.2f}\n"
                content += f"  - 均值: {stats.get('mean', 0):,.2f}\n"
                content += f"  - 范围: {stats.get('min', 0):,.2f} ~ {stats.get('max', 0):,.2f}\n"
        
        # 添加操作按钮
        buttons = [
            {"text": "查看详情", "type": "primary", "value": "view_details"},
            {"text": "导出数据", "type": "default", "value": "export_data"},
            {"text": "重新分析", "type": "default", "value": "reanalyze"}
        ]
        
        return self.send_card_message(title, content, buttons)
    
    def start_monitoring(self, interval: int = 300):
        """启动监控线程（模拟定期检查）"""
        def monitor():
            while self.running:
                # 这里可以添加定期检查逻辑
                # 例如：检查新消息、定时发送报告等
                time.sleep(interval)
        
        self.running = True
        thread = threading.Thread(target=monitor, daemon=True)
        thread.start()
        print(f"✅ 监控已启动，检查间隔: {interval}秒")
    
    def stop_monitoring(self):
        """停止监控"""
        self.running = False
        print("🛑 监控已停止")

def main():
    """主函数"""
    print("🤖 简易飞书机器人配置")
    print("=" * 50)
    
    # 获取Webhook地址
    webhook_url = input("请输入飞书机器人Webhook地址: ").strip()
    
    if not webhook_url.startswith("https://open.feishu.cn/open-apis/bot/v2/hook/"):
        print("❌ Webhook地址格式不正确")
        return
    
    # 创建机器人实例
    bot = SimpleFeishuBot(webhook_url)
    
    # 测试连接
    print("\n🔗 测试连接...")
    if bot.send_message("🤖 机器人连接测试成功！"):
        print("✅ 连接测试成功！")
    else:
        print("❌ 连接测试失败，请检查Webhook地址")
        return
    
    # 功能菜单
    while True:
        print("\n" + "=" * 50)
        print("📋 功能菜单")
        print("1. 发送文本消息")
        print("2. 发送卡片消息")
        print("3. 发送测试报告")
        print("4. 启动定期监控")
        print("5. 退出")
        
        choice = input("\n请选择功能 (1-5): ").strip()
        
        if choice == "1":
            text = input("请输入消息内容: ").strip()
            at_users = input("请输入要@的用户ID（多个用逗号分隔，回车跳过）: ").strip()
            users = [u.strip() for u in at_users.split(",")] if at_users else None
            
            if bot.send_message(text, users):
                print("✅ 消息发送成功")
            else:
                print("❌ 消息发送失败")
                
        elif choice == "2":
            title = input("请输入卡片标题: ").strip()
            content = input("请输入卡片内容: ").strip()
            
            if bot.send_card_message(title, content):
                print("✅ 卡片发送成功")
            else:
                print("❌ 卡片发送失败")
                
        elif choice == "3":
            # 模拟测试数据
            test_data = {
                "total_records": 156,
                "columns": ["销售额", "订单数", "客户数", "利润率"],
                "summary": {
                    "销售额": {"sum": 1250000, "mean": 8012.82, "min": 500, "max": 25000},
                    "订单数": {"sum": 156, "mean": 1.0, "min": 1, "max": 5},
                    "利润率": {"sum": 0.25, "mean": 0.18, "min": 0.05, "max": 0.35}
                }
            }
            
            report_type = input("请输入报告类型 (daily/weekly/monthly): ").strip() or "daily"
            
            if bot.send_report(test_data, report_type):
                print("✅ 报告发送成功")
            else:
                print("❌ 报告发送失败")
                
        elif choice == "4":
            interval = input("请输入检查间隔（秒，默认300）: ").strip()
            interval = int(interval) if interval.isdigit() else 300
            bot.start_monitoring(interval)
            input("监控已启动，按回车键停止...")
            bot.stop_monitoring()
            
        elif choice == "5":
            print("👋 再见！")
            break
            
        else:
            print("❌ 无效选择")

if __name__ == "__main__":
    main()