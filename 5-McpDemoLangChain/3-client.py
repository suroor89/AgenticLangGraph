from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain.agents import create_agent
from langchain_groq import ChatGroq

import os
from dotenv import load_dotenv
load_dotenv()

import asyncio

async def main():
    # Create a MultiServerMCPClient to connect to multiple MCP servers
    mcp_client = MultiServerMCPClient(
        {
            "math":{
                "command": "python",
                "args": ["1-mathserver.py"], ## Ensure correct absolute path 
                "transport": "stdio"
            },
            "weather":{
                "url": "http://localhost:8000/mcp",
                "transport": "streamable-http"
            }
        }
    )

    os.environ["GROQ_API_KEY"] = os.getenv("GROQ_API_KEY")


    tools = await mcp_client.get_tools()
    # Create a ChatGroq model
    chat_model = ChatGroq(model="openai/gpt-oss-120b")

    # Create a React agent with the chat model and the MCP client
    react_agent = create_agent(
    model=chat_model,
    tools=tools,
)


    # Get the response from the agent
    math_response = await react_agent.ainvoke(
        {
            "messages": [
                {"role": "user", "content": "What's (10+10) * 100?"}
            ]

        }
    )

    weather_response = await react_agent.ainvoke(
        {
            "messages": [
                {"role": "user", "content": "What's the weather in New York?"}
            ]

        }
    )
    
    print("Math Response:", math_response['messages'][-1].content)
    print("Weather Response:", weather_response['messages'][-1].content)


asyncio.run(main())    