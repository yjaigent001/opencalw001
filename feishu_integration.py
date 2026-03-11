#!/usr/bin/env python3
"""
飞书集成脚本 - 基础版本
功能：连接飞书开放平台，实现消息发送和表格读取
"""

import os
import json
import requests
from typing import Dict, List, Optional
import pandas as pd
from datetime import datetime

class FeishuClient:
    """飞书开放平台客户端"""
    
    def __init__(self, app_id: str, app_secret: str):
        self.app_id = app_id
        self.app_secret = app_secret
        self.base_url = "https://open.feishu.cn/open-apis"
        self.access_token = None
        self.token_expire_time = None
        
    def get_access_token(self) -> str:
        """获取访问令牌"""
        if self.access_token and self.token_expire_time and datetime.now() < self.token_expire_time:
            return self.access_token
            
        url = f"{self.base_url}/auth/v3/tenant_access_token/internal"
        headers = {"Content-Type": "application/json; charset=utf-8"}
        data = {
            "app_id": self.app_id,
            "app_secret": self.app_secret
        }
        
        response = requests.post(url, headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            if result.get("code") == 0:
                self.access_token = result["tenant_access_token"]
                # 令牌有效期通常为2小时，这里设置1.5小时刷新
                self.token_expire_time = datetime.now().timestamp() + 5400
                return self.access_token
            else:
                raise Exception(f"获取token失败: {result.get('msg')}")
        else:
            raise Exception(f"HTTP请求失败: {response.status_code}")
    
    def send_message(self, receive_id: str, msg_type: str, content: Dict, 
                    receive_id_type: str = "open_id") -> Dict:
        """发送消息"""
        token = self.get_access_token()
        url = f"{self.base_url}/im/v1/messages"
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=utf-8"
        }
        params = {"receive_id_type": receive_id_type}
        data = {
            "receive_id": receive_id,
            "msg_type": msg_type,
            "content": json.dumps(content, ensure_ascii=False)
        }
        
        response = requests.post(url, headers=headers, params=params, json=data)
        return response.json()
    
    def get_sheet_data(self, spreadsheet_token: str, range_address: str = "") -> Dict:
        """获取表格数据"""
        token = self.get_access_token()
        
        if range_address:
            url = f"{self.base_url}/sheets/v2/spreadsheets/{spreadsheet_token}/values/{range_address}"
        else:
            url = f"{self.base_url}/sheets/v2/spreadsheets/{spreadsheet_token}/values"
            
        headers = {
            "Authorization": f"Bearer {token}",
            "Content-Type": "application/json; charset=utf-8"
        }
        
        response = requests.get(url, headers=headers)
        return response.json()
    
    def analyze_sales_data(self, spreadsheet_token: str, sheet_range: str = "") -> Dict:
        """分析销售数据"""
        # 获取数据
        result = self.get_sheet_data(spreadsheet_token, sheet_range)
        
        if result.get("code") != 0:
            return {"error": f"获取数据失败: {result.get('msg')}"}
        
        # 解析数据
        data = result.get("data", {})
        values = data.get("valueRange", {}).get("values", [])
        
        if not values:
            return {"error": "表格数据为空"}
        
        # 转换为DataFrame进行分析
        df = pd.DataFrame(values[1:], columns=values[0])
        
        # 基础分析
        analysis = {
            "total_records": len(df),
            "columns": list(df.columns),
            "summary": {}
        }
        
        # 尝试识别数值列进行分析
        numeric_columns = []
        for col in df.columns:
            try:
                # 尝试转换为数值
                df[col] = pd.to_numeric(df[col], errors='coerce')
                if not df[col].isna().all():
                    numeric_columns.append(col)
            except:
                continue
        
        for col in numeric_columns:
            analysis["summary"][col] = {
                "sum": float(df[col].sum()),
                "mean": float(df[col].mean()),
                "min": float(df[col].min()),
                "max": float(df[col].max()),
                "std": float(df[col].std())
            }
        
        return analysis
    
    def generate_report(self, analysis_result: Dict, report_type: str = "daily") -> str:
        """生成报表文本"""
        report = f"# 📊 {report_type.capitalize()} 数据分析报告\n"
        report += f"生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n\n"
        
        if "error" in analysis_result:
            report += f"❌ 错误: {analysis_result['error']}\n"
            return report
        
        report += f"## 📈 数据概览\n"
        report += f"- 总记录数: {analysis_result.get('total_records', 0)} 条\n"
        report += f"- 数据列: {', '.join(analysis_result.get('columns', []))}\n\n"
        
        report += "## 📋 统计分析\n"
        for col, stats in analysis_result.get("summary", {}).items():
            report += f"### {col}\n"
            report += f"- 总和: {stats.get('sum', 0):,.2f}\n"
            report += f"- 平均值: {stats.get('mean', 0):,.2f}\n"
            report += f"- 最小值: {stats.get('min', 0):,.2f}\n"
            report += f"- 最大值: {stats.get('max', 0):,.2f}\n"
            report += f"- 标准差: {stats.get('std', 0):,.2f}\n\n"
        
        report += "## 💡 分析建议\n"
        report += "1. 检查数据完整性\n"
        report += "2. 关注异常值\n"
        report += "3. 定期更新分析\n"
        
        return report

def main():
    """主函数"""
    print("🚀 飞书集成配置工具")
    print("=" * 50)
    
    # 读取凭证
    try:
        with open("feishu_credentials.md", "r", encoding="utf-8") as f:
            content = f.read()
    except FileNotFoundError:
        print("❌ 未找到凭证文件 feishu_credentials.md")
        print("请先填写你的飞书凭证")
        return
    
    # 这里需要用户输入实际凭证
    print("📝 请配置你的飞书凭证:")
    app_id = input("请输入 App ID: ").strip()
    app_secret = input("请输入 App Secret: ").strip()
    
    if not app_id or not app_secret:
        print("❌ 凭证不能为空")
        return
    
    # 创建客户端
    try:
        client = FeishuClient(app_id, app_secret)
        token = client.get_access_token()
        print(f"✅ 飞书连接成功! Token: {token[:20]}...")
        
        # 测试功能
        print("\n🔧 可用功能:")
        print("1. 发送测试消息")
        print("2. 分析表格数据")
        print("3. 生成报表")
        
        choice = input("\n请选择功能 (1-3): ").strip()
        
        if choice == "1":
            # 发送测试消息
            receive_id = input("请输入接收者ID (open_id/user_id/email): ").strip()
            message = input("请输入消息内容: ").strip()
            
            result = client.send_message(
                receive_id=receive_id,
                msg_type="text",
                content={"text": message}
            )
            print(f"📨 发送结果: {result}")
            
        elif choice == "2":
            # 分析表格数据
            spreadsheet_token = input("请输入表格token: ").strip()
            sheet_range = input("请输入范围 (如 A1:D100，回车跳过): ").strip()
            
            if not sheet_range:
                sheet_range = ""
                
            print("⏳ 正在分析数据...")
            analysis = client.analyze_sales_data(spreadsheet_token, sheet_range)
            print(f"📊 分析结果: {json.dumps(analysis, indent=2, ensure_ascii=False)}")
            
            # 生成报表
            report = client.generate_report(analysis, "测试分析")
            print(f"\n📄 生成报表:\n{report}")
            
        elif choice == "3":
            print("📋 报表功能需要先分析数据")
            
        else:
            print("❌ 无效选择")
            
    except Exception as e:
        print(f"❌ 错误: {str(e)}")

if __name__ == "__main__":
    main()