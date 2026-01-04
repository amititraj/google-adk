from typing import AsyncGenerator
from typing_extensions import override
from google.adk.agents import LlmAgent, BaseAgent, ParallelAgent, SequentialAgent
from google.adk.agents.invocation_context import InvocationContext
from google.genai import types
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.events import Event
from pydantic import BaseModel, Field
from utility.logging import logger
from dotenv import load_dotenv
from agents.content_generator_agent import content_generator
from agents.linkedin_llm_agent import linkedin_llm_agent
from agents.medium_llm_agent import medium_llm_agent
from agents.final_blog_agent import final_blog_llm_agent 

import os

load_dotenv()

# Check if key exists (don't print the whole key for security)
if os.getenv("GOOGLE_API_KEY"):
    print("Key successfully loaded!")
else:
    print("Key NOT found. Check .env file location.")

APP_NAME:str = "blog_app"
USER_ID:str = "aitraj"
SESSION_ID:str = "123344"
MODEL_NAME:str = "gemini-2.5-flash-lite"

class BlogFlowAgent(BaseAgent):
    content_generator: LlmAgent
    linkedin_llm_agent: LlmAgent
    parallel_agent: ParallelAgent
    sequential_agent: SequentialAgent
    medium_llm_agent: LlmAgent    
    final_blog_llm_agent: LlmAgent

    model_config = {"arbitrary_types_allowed": True}

    def __init__(
        self,
        name: str,
        content_generator: LlmAgent,
        linkedin_llm_agent: LlmAgent,
        medium_llm_agent: LlmAgent,        
        final_blog_llm_agent: LlmAgent,        
        ):
        """
        Initializes the BlogFlowAgent.

        Args:
            name: The name of the agent.
            content_generator: An LlmAgent to generate the initial Blog.
            linkedin_llm_agent: An LlmAgent to generate LinkedIn posts.
            medium_llm_agent: An LlmAgent to generate Medium posts.
            youtube_llm_agent: An LlmAgent to generate YouTube scripts.
            parallel_agent: A ParallelAgent to run multiple agents in parallel.
            sequential_agent: A SequentialAgent to run agents in sequence.
        """
        parallel_agent = ParallelAgent(
            name="ParallelContentGenerators",sub_agents=[linkedin_llm_agent, medium_llm_agent])
        
        sequential_agent = SequentialAgent(
            name="SequentialBlogFlow",  
            sub_agents=[content_generator, parallel_agent, final_blog_llm_agent]
        )

        super().__init__(name=name, content_generator=content_generator, linkedin_llm_agent=linkedin_llm_agent, 
                         medium_llm_agent=medium_llm_agent, parallel_agent=parallel_agent,
                         sequential_agent=sequential_agent, final_blog_llm_agent=final_blog_llm_agent)
        
    @override
    async def _run_async_impl(
        self, ctx: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        """        
        Implements the custom orchestration logic for the blog workflow.        
        """
        logger.info(f"[{self.name}] Starting Blog generation workflow.")

        # Sequential Processing
        logger.info(f"[{self.name}] Running Sequential Flow...")
        
        # Use the sequential_agent instance attribute assigned during init
        async for event in self.sequential_agent.run_async(ctx):
            logger.info(f"[{self.name}] Event from Sequential Flow: {event.model_dump_json(indent=2, exclude_none=True)}")
            yield event

        # logger.info(f"[{self.name}] Running Parallel Flow...")
        # # Use the parallel_agent instance attribute assigned during init
        # async for event in self.parallel_agent.run_async(ctx):
        #     logger.info(f"[{self.name}] Event from Parallel Flow: {event.model_dump_json(indent=2, exclude_none=True)}")
        #     yield event

        logger.info(f"[{self.name}] Blog generation workflow completed.")

root_agent = BlogFlowAgent(
    name="blog_flow_agent",
    content_generator=content_generator,
    linkedin_llm_agent=linkedin_llm_agent,
    medium_llm_agent=medium_llm_agent,    
    final_blog_llm_agent=final_blog_llm_agent,)

INITIAL_STATE = {"topic": "Blog on Pydantic models in Python"}

# --- Setup Runner and Session ---
async def setup_session_and_runner():
    session_service = InMemorySessionService()
    session = await session_service.create_session(app_name=APP_NAME, user_id=USER_ID, session_id=SESSION_ID, state=INITIAL_STATE)
    logger.info(f"Initial session state: {session.state}")
    runner = Runner(
        agent=root_agent, # Pass the custom orchestrator agent
        app_name=APP_NAME,
        session_service=session_service
    )
    return session_service, runner

# --- Function to Interact with the Agent ---
async def call_agent_async(user_input_topic: str):
    """
    Sends a new topic to the agent (overwriting the initial one if needed)
    and runs the workflow.
    """

    session_service, runner = await setup_session_and_runner()

    current_session = await session_service.get_session(app_name=APP_NAME, 
                                                  user_id=USER_ID, 
                                                  session_id=SESSION_ID)
    if not current_session:
        logger.error("Session not found!")
        return

    current_session.state["topic"] = user_input_topic
    logger.info(f"Updated session state topic to: {user_input_topic}")

    content = types.Content(role='user', parts=[types.Part(text=f"Generate a blog about: {user_input_topic}")])
    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    final_response = "No final response captured."
    async for event in events:
        if event.is_final_response() and event.content and event.content.parts:
            logger.info(f"Potential final response from [{event.author}]: {event.content.parts[0].text}")
            final_response = event.content.parts[0].text

    print("\n--- Agent Interaction Result ---")
    print("Agent Final Response: ", final_response)

    final_session = await session_service.get_session(app_name=APP_NAME, 
                                                user_id=USER_ID, 
                                                session_id=SESSION_ID)
    print("Final Session State:")
    import json
    print(json.dumps(final_session.state, indent=2))
    print("-----------------------END-------------------\n")
    return final_response