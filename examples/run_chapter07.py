#!/usr/bin/env python3
"""
运行chapter07_basic_setup.py的便捷脚本
在IDE中直接运行此文件即可启动演示
"""

import os
import sys

# 添加项目根目录到Python路径
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, project_root)

# 检查环境变量
env_file = os.path.join(project_root, '.env')
if not os.path.exists(env_file):
    print("⚠️  警告: 未找到.env文件，请先配置API密钥")
    print("📋 请复制.env.example为.env并填入你的API密钥")
    print("💡 提示: 需要配置LLM_API_KEY等环境变量")
else:
    print("✅ 找到.env配置文件")

# 检查Ollama服务是否运行
try:
    import requests
    response = requests.get("http://localhost:11434/api/tags", timeout=5)
    if response.status_code == 200:
        print("✅ Ollama服务正在运行")
    else:
        print("⚠️  Ollama服务可能有问题")
except Exception as e:
    print(f"❌ 无法连接到Ollama服务: {e}")
    print("💡 请确保Ollama已启动: ollama serve")

# 导入并运行主程序
try:
    # 先检查hello_agents包是否能导入
    import hello_agents
    print("✅ hello_agents包导入成功")
    
    # 导入chapter07模块
    from chapter07_basic_setup import main
    
    print("🚀 启动HelloAgents第7章演示...")
    main()
    
except ImportError as e:
    print(f"❌ 导入错误: {e}")
    print("💡 尝试安装hello_agents包...")
    
    # 尝试安装包
    try:
        import subprocess
        result = subprocess.run([
            sys.executable, "-m", "pip", "install", "-e", project_root
        ], capture_output=True, text=True, cwd=project_root)
        
        if result.returncode == 0:
            print("✅ hello_agents包安装成功")
            print("🚀 重新启动演示...")
            from chapter07_basic_setup import main
            main()
        else:
            print(f"❌ 安装失败: {result.stderr}")
            print("💡 请手动运行: pip install -e .")
            
    except Exception as install_error:
        print(f"❌ 安装过程中出错: {install_error}")
        
except Exception as e:
    print(f"❌ 运行错误: {e}")
    print("💡 请检查环境变量配置和依赖安装")