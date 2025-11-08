"""最简 FunctionCallAgent 示例"""

import os
from hello_agents.agents import FunctionCallAgent
from hello_agents.core.llm import HelloAgentsLLM
from hello_agents.tools.registry import ToolRegistry


def get_horoscope(sign: str) -> str:
    sample_data = {
        "白羊座": "保持耐心，合作能带来额外好运。",
        "金牛座": "适合整理计划，财务上保持谨慎。",
        "双子座": "沟通顺畅，适合推进新想法。",
        "巨蟹座": "关注家人需求，情绪管理很重要。",
    }
    return sample_data.get(sign.strip(), "今天以平静面对生活，一切都会慢慢变好。")


def main() -> None:
    # 需提前配置 OPENAI_API_KEY，或在 HelloAgentsLLM 中传入 api_key/base_url
    # 使用环境变量中的配置，如果没有则使用默认值
    model = os.getenv("LLM_MODEL_ID", "gpt-4o-mini")
    api_key = os.getenv("LLM_API_KEY")
    base_url = os.getenv("LLM_BASE_URL")
    
    print(f"使用模型: {model}")
    print(f"API密钥: {'已配置' if api_key else '未配置'}")
    print(f"Base URL: {base_url or '默认值'}")
    
    llm = HelloAgentsLLM(
        model=model,
        api_key=api_key,
        base_url=base_url
    )

    registry = ToolRegistry()
    registry.register_function(
        name="get_horoscope",
        description="Get today's horoscope for an astrological sign.",
        func=get_horoscope,
    )

    agent = FunctionCallAgent(
        name="demo-agent",
        llm=llm,
        tool_registry=registry,
    )

    question = "请告诉我金牛座今天的运势，并说明是如何得到信息的。"
    answer = agent.run(question)
    print("Agent:", answer)


if __name__ == "__main__":
    main()
