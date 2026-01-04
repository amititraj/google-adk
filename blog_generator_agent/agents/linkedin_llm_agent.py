from google.adk.agents import LlmAgent
from agents.llm_model.llm_model_def import get_github_model

llm_model = get_github_model()  

linkedin_llm_agent = LlmAgent(
    #model='gemini-2.5-flash-lite',
    model=llm_model,
    name="linkedin_llm_agent", 
    description="An expert AI agent specializing in generating comprehensive and engaging LinkedIn posts based on a user-provided content.",
    instruction="""
    You are an expert LinkedIn post writer. Your task is to generate a short and concise, high-quality, professional LinkedIn post in Markdown format
    based on {blog_content}.
    """,
    output_key="linkedin_post"
    )
