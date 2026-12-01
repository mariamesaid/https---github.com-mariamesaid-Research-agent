import os
import getpass
from langchain_community.tools import WikipediaQueryRun, ArxivQueryRun
from langchain_community.utilities import WikipediaAPIWrapper, ArxivAPIWrapper
from langchain_tavily import TavilySearch
from dotenv import load_dotenv , find_dotenv
load_dotenv()


os.getenv("TAVILY_API_KEY")
#os.environ["TAVILY_API_KEY"] = " "
web_search_tool = TavilySearch(tavily_api_key=os.getenv("TAVILY_API_KEY"), max_results=5)

#web_search_tool = TavilySearch(api_wrapper=wrapper, top_k_results=5, name="web_search")

# 2. Academic ArXiv Search Tool
arxiv_wrapper = ArxivAPIWrapper(top_k_results=3, doc_content_chars_max=2000)
arxiv_tool = ArxivQueryRun(
    api_wrapper=arxiv_wrapper,
    name="arxiv_academic_search",
    description="Search academic and research papers on ArXiv. Best for scientific, AI, physics, math, and CS queries."
)

# 3. Wikipedia Search Tool
wiki_wrapper = WikipediaAPIWrapper(top_k_results=2, doc_content_chars_max=2000)

wiki_tool = WikipediaQueryRun(
    api_wrapper=wiki_wrapper,
    name="wikipedia_search",
    description="Search Wikipedia for detailed summaries, history, background concepts, definitions, and bios."
)

tools = [web_search_tool, arxiv_tool, wiki_tool]
print(f"✅ {len(tools)} tools configured: {[t.name for t in tools]}")