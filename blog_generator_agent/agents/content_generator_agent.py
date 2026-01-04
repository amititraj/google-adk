from google.adk.agents import LlmAgent
from google.adk.tools.google_search_tool import GoogleSearchTool
from agents.llm_model.llm_model_def import get_github_model
from crewai_tools import SerperDevTool

search_tool = GoogleSearchTool()
serper_tool = SerperDevTool()
llm_model = get_github_model()

def search_web(query: str) -> str:
    """
    Search the internet for real-time information and news.
    Args:
        query: The search term to look up.
    """
    return serper_tool.run(search_query=query)

content_generator = LlmAgent(
    #model='gemini-2.5-flash-lite',
    model=llm_model,
    name="content_generator",
    description="An expert AI agent specializing in generating comprehensive and engaging blog post content based on a user-provided topic.",
    instruction="""
    You are an expert blog content writer. 
    Your task is to generate a full, high-quality, professional blog post in Markdown format.
    
    1.  **Research:** Use the search tool only if needed to gather the latest information, statistics, and key talking points related to the user's topic.
    2.  **Structure:** The final output must be a well-structured blog post including: A catchy title (#), an introduction, several sections with descriptive subheadings (##), and a strong conclusion.
    3.  **Accuracy:** Ensure all factual claims are backed by the information gathered from the search tool.
    4.  **Formatting:** Produce the final content in **Markdown format**.
    """,
    #tools=[search_tool],
    tools=[search_web],
    output_key="blog_content"
)