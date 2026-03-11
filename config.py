"""
飞书集成配置文件
"""

import os
from dotenv import load_dotenv

# 加载环境变量
load_dotenv()

class Config:
    """配置类"""
    
    # 飞书凭证
    FEISHU_APP_ID = os.getenv("FEISHU_APP_ID", "")
    FEISHU_APP_SECRET = os.getenv("FEISHU_APP_SECRET", "")
    FEISHU_VERIFICATION_TOKEN = os.getenv("FEISHU_VERIFICATION_TOKEN", "")
    FEISHU_ENCRYPT_KEY = os.getenv("FEISHU_ENCRYPT_KEY", "")
    
    # 服务器配置
    SERVER_HOST = os.getenv("SERVER_HOST", "0.0.0.0")
    SERVER_PORT = int(os.getenv("SERVER_PORT", "8000"))
    
    # Webhook配置
    WEBHOOK_PATH = "/feishu/webhook"
    
    # 数据库配置
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./feishu.db")
    
    # 日志配置
    LOG_LEVEL = os.getenv("LOG_LEVEL", "INFO")
    LOG_FILE = os.getenv("LOG_FILE", "feishu_integration.log")
    
    # 业务配置
    DEFAULT_REPORT_TYPES = ["daily", "weekly", "monthly"]
    SUPPORTED_SHEET_TYPES = ["sales", "inventory", "customer", "finance"]
    
    @classmethod
    def validate(cls):
        """验证配置"""
        errors = []
        
        if not cls.FEISHU_APP_ID:
            errors.append("FEISHU_APP_ID 未设置")
        if not cls.FEISHU_APP_SECRET:
            errors.append("FEISHU_APP_SECRET 未设置")
            
        return errors
    
    @classmethod
    def print_config(cls):
        """打印配置信息（隐藏敏感信息）"""
        print("=" * 50)
        print("飞书集成配置")
        print("=" * 50)
        print(f"App ID: {cls.FEISHU_APP_ID[:8]}...{cls.FEISHU_APP_ID[-4:] if len(cls.FEISHU_APP_ID) > 12 else ''}")
        print(f"App Secret: {'*' * 20}")
        print(f"服务器: {cls.SERVER_HOST}:{cls.SERVER_PORT}")
        print(f"Webhook路径: {cls.WEBHOOK_PATH}")
        print(f"数据库: {cls.DATABASE_URL}")
        print(f"日志级别: {cls.LOG_LEVEL}")
        print("=" * 50)