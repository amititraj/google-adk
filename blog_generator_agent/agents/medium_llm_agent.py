from google.adk.agents import LlmAgent
from agents.llm_model.llm_model_def import get_github_model

llm_model = get_github_model()  

medium_llm_agent = LlmAgent(
    #model='gemini-2.5-flash-lite',
    model=llm_model,
    name="medium_llm_agent", 
    description="An expert AI agent specializing in generating comprehensive and engaging Medium articles based on a user-provided content.",
    instruction="""
    You are an expert Medium article writer. Your task is to generate a short and concise, high-quality, professional Medium article in Markdown format
    based on {blog_content}.
    """,
    output_key="medium_post"
    )
