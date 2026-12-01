from dotenv import load_dotenv, find_dotenv
from langchain.agents import create_agent

load_dotenv()
from asyncio import tools
from src.llm import llm 
from src.config import config
from src.prompts import SYSTEM_PROMPT
from src.config import Max_steps
from langgraph.prebuilt import create_react_agent, ToolNode
import os
import getpass
from src.tool import tools
os.getenv("GROQ_API_KEY") 
os.getenv("TAVILY_API_KEY")  

#os.environ["TAVILY_API_KEY"] = " "
#os.environ["GROQ_API_KEY"] = " "

tool_node = ToolNode(tools, handle_tool_errors=True)

research_agent = create_react_agent(
    model=llm,
    tools=tool_node,
    prompt=SYSTEM_PROMPT
)

print("✅ Research Agent built successfully!")

from langchain_core.messages import HumanMessage
from langgraph.errors import GraphRecursionError
from IPython.display import display, Markdown
  # LangGraph's default limit (25) is easy to hit for multi-search research

def run_research(query: str):
    """Runs the research agent and visualizes its reasoning stream."""
    print("=" * 70)
    print(f"🔬 RESEARCH QUERY: {query}")
    print("=" * 70 + "\n")

    inputs = {"messages": [HumanMessage(content=query)]}
    final_response = ""
    seen = 0  # stream_mode="values" re-sends the full history; only print new messages

    try:
        run_config = {"recursion_limit": config.Max_steps}
        for chunk in research_agent.stream(inputs, config=run_config, stream_mode="values"):
          new_messages = chunk["messages"][seen:]
          seen = len(chunk["messages"])
        for msg in new_messages:
                if msg.type == "ai":
                    for tc in msg.tool_calls:
                        print(f"🛠️  [Agent Action] Calling Tool: `{tc['name']}` with args: {tc['args']}")
                    if msg.content and not msg.tool_calls:
                        final_response = msg.content
                elif msg.type == "tool":
                    status = "❌ error" if getattr(msg, "status", "") == "error" else f"{len(msg.content)} chars received"
                    print(f"📥 [Tool Result: {msg.name}] ({status})")
    except GraphRecursionError:
        print(f"\n⚠️ Agent hit the {Max_steps}-step limit before finishing. Try a narrower question or raise MAX_STEPS.")

    print("\n" + "=" * 70)
    print("📋 FINAL RESEARCH REPORT")
    print("=" * 70)
    if final_response:
        display(Markdown(final_response))
    else:
        print("(No final report was produced.)")
    return final_response