from google.adk.agents import LlmAgent
from agents.models.blog_model import BlogModel
from agents.llm_model.llm_model_def import get_github_model

llm_model = get_github_model()  

final_blog_llm_agent = LlmAgent(
    #model='gemini-2.5-flash-lite',
    model=llm_model,
    name="final_blog_llm_agent", 
    description="An expert AI agent specializing in generating comprehensive and engaging blog for Youtube, Linkedin & Medium.",
    instruction="""
    You are provided with two distinct pieces of content:

    LinkedIn Draft: {linkedin_post}

    Medium Draft: {medium_post}    

    Your Task: Populate the BlogModel schema.

    Assign the content from the LinkedIn Draft to the linkedin_post field.

    Assign the content from the Medium Draft to the medium_article field.    

    Return the result strictly as a structured object.
    """,
    output_schema=BlogModel,
    output_key="final_blog_post"
    )
