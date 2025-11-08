#!/usr/bin/env python3
"""
调试版本 - 直接使用源码，不安装包
便于在IDE中调试源码
"""

import os
import sys

# 添加项目根目录和源码目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
hello_agents_path = os.path.join(project_root, 'hello_agents')

# 按顺序添加路径，确保源码优先
sys.path.insert(0, hello_agents_path)  # 源码目录
sys.path.insert(0, project_root)       # 项目根目录

print("🔧 调试模式启动 - 直接使用源码")
print(f"📁 源码路径: {hello_agents_path}")

# 检查环境变量
env_file = os.path.join(project_root, '.env')
if os.path.exists(env_file):
    print("✅ 找到.env配置文件")
    # 加载环境变量但不安装包
    from dotenv import load_dotenv
    load_dotenv(env_file)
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

# 测试源码导入
try:
    # 直接导入源码模块
    from hello_agents.core.llm import HelloAgentsLLM
    from hello_agents.core.config import Config
    
    print("✅ 源码导入成功 - 可以调试了！")
    
    # 创建配置
    config = Config()
    print(f"📋 当前配置: model={config.default_model}, provider={config.default_provider}")
    
    # 导入并运行chapter07
    from chapter07_basic_setup import main
    
    print("🚀 启动调试演示...")
    print("💡 提示: 现在可以设置断点调试源码了！")
    
    main()
    
except ImportError as e:
    print(f"❌ 导入错误: {e}")
    print("💡 检查源码路径是否正确")
    
except Exception as e:
    print(f"❌ 运行错误: {e}")
    import traceback
    traceback.print_exc()

print("\n🎯 调试完成！")