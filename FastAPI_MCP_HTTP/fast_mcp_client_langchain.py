import asyncio
import httpx
from gen_ai_hub.proxy.langchain.openai import ChatOpenAI
from langchain.tools import StructuredTool
from langchain_core.messages import SystemMessage, HumanMessage

BASE_URL = ""     # server URL goes here

# SAP AI Core LLM
gpt = ChatOpenAI(deployment_id="", temperature=0.2)

async def fetch_tools():
    """Fetch all tools from MCP server dynamically"""
    async with httpx.AsyncClient() as client:
        resp = await client.get(f"{BASE_URL}/mcp/tools")
        resp.raise_for_status()
        return resp.json()  # Should return list of {name, inputSchema, description}

def wrap_tool(tool):
    """Convert MCP tool info into a LangChain StructuredTool"""
    async def call_tool(**kwargs):
        async with httpx.AsyncClient() as client:
            resp = await client.post(f"{BASE_URL}/mcp/call/{tool['name']}", json=kwargs)
            resp.raise_for_status()
            return {"result": resp.text}

    return StructuredTool(
        name=tool["name"],
        description=tool.get("description", ""),
        func=call_tool
    )

async def main():
    tools_info = await fetch_tools()
    tools = [wrap_tool(tool) for tool in tools_info]

    prompt = "Get the forecast for latitude 30.0 and longitude -97.0"
    llm_with_tools = gpt.bind_tools(tools)
    
    messages = [
        SystemMessage(content="You are a helpful assistant. Use tools if needed."),
        HumanMessage(content=prompt)
    ]
    
    result = llm_with_tools.invoke(messages)
    print("LLM Tool Calls:", result)

asyncio.run(main())
