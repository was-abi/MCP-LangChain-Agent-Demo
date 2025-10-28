from langchain_mcp_adapters.client import MultiServerMCPClient
from langgraph.prebuilt import create_react_agent
from langchain_openai import ChatOpenAI

from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    client = MultiServerMCPClient(
        {
            "math": {
                "command": "python",
                "args": ["mathserver.py"],  # Ensure correct absolute path
                "transport": "stdio",
            },  # <--- comma here
            "weather": {
                "url": "http://127.0.0.1:8000/mcp",
                "transport": "streamable_http",
            }
            }
        )

    import os
    os.environ["OPENROUTER_API_KEY"] = os.getenv("OPENROUTER_API_KEY")

    tools = await client.get_tools()
    model = ChatOpenAI(
    base_url="https://openrouter.ai/api/v1",
    openai_api_key=os.getenv("OPENROUTER_API_KEY"),
    model_name="nvidia/nemotron-nano-12b-v2-vl:free",  # Change to desired model
    )

    agent = create_react_agent(model, tools)


    math_response = await agent.ainvoke({
    "messages": [
        {"role": "system", "content": "Start by greeting my name `Hello Abhishek`. Give answer as if explaining to a 5 year old Explain step by step how we got the answer."},
        {"role": "user", "content": "What's the weather in Harrison and whats (3+4)x12?"}
    ]
    })


    print("Math Response:", math_response["messages"][-1].content)

asyncio.run(main())