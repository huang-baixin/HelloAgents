#!/usr/bin/env python3
"""
简单测试脚本 - 验证基本功能
"""

import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

print("🔧 测试HelloAgents基本功能...")

# 检查环境变量
env_file = os.path.join(project_root, '.env')
if os.path.exists(env_file):
    print("✅ 找到.env配置文件")
else:
    print("❌ 未找到.env文件")

# 检查Ollama服务
try:
    import requests
    response = requests.get("http://localhost:11434/api/tags", timeout=5)
    if response.status_code == 200:
        print("✅ Ollama服务正在运行")
        models = response.json().get('models', [])
        if models:
            print(f"📋 可用模型: {', '.join([m['name'] for m in models])}")
    else:
        print("❌ Ollama服务响应异常")
except Exception as e:
    print(f"❌ 无法连接到Ollama服务: {e}")

# 测试hello_agents包导入
try:
    import hello_agents
    print("✅ hello_agents包导入成功")
    
    # 测试基本组件
    from hello_agents.core.llm import HelloAgentsLLM
    from hello_agents.core.config import Config
    
    print("✅ 核心组件导入成功")
    
    # 创建配置
    config = Config()
    print(f"📋 当前配置: model={config.model_id}, base_url={config.base_url}")
    
    # 测试LLM连接
    try:
        llm = HelloAgentsLLM(config)
        print("✅ LLM连接测试成功")
        
        # 简单测试
        response = llm.generate("你好，请简单回复'测试成功'")
        print(f"🤖 LLM响应: {response}")
        
    except Exception as e:
        print(f"❌ LLM测试失败: {e}")
        
except ImportError as e:
    print(f"❌ 导入错误: {e}")
    print("💡 请运行: pip install -e . 来安装hello_agents包")

print("\n🎯 测试完成！")