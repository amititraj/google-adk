from typing import AsyncGenerator
from typing_extensions import override
from google.adk.agents import LlmAgent, BaseAgent, ParallelAgent, SequentialAgent
from google.adk.agents.invocation_context import InvocationContext
from google.genai import types
from google.adk.sessions import InMemorySessionService
from google.adk.runners import Runner
from google.adk.events import Event
from pydantic import BaseModel, Field
from dotenv import load_dotenv
from utility import logger
from models import TripPlan
from agents.detail_plan_agent import detail_plan
import json
import os

load_dotenv()


APP_NAME:str = "travel_planner_app"
USER_ID:str = "aitraj"
SESSION_ID:str = "123344"


class TravelPlanAgent(BaseAgent):    
    detail_plan: LlmAgent
    sequential_agent: SequentialAgent
    model_config = {"arbitrary_types_allowed": True}

    def __init__(
        self,
        name: str,
        detail_plan: LlmAgent,
        ):
        """
        Initializes the TravelPlanAgent.

        Args:
            name: The name of the agent.
            detail_plan_agent: An LlmAgent to create detailed travel plans.
        """
        
        sequential_agent = SequentialAgent(
            name="TravelPlanSequentialAgent",
            sub_agents=[detail_plan],
        )

        super().__init__(name=name,detail_plan=detail_plan, sequential_agent=sequential_agent)
                         
        
    @override
    async def _run_async_impl(
        self, ctx: InvocationContext
    ) -> AsyncGenerator[Event, None]:
        """        
        Implements the custom orchestration logic for the travel plan workflow.        
        """
        logger.info(f"[{self.name}] Starting Trip planner workflow.")

        # Detail Processing
        logger.info(f"[{self.name}] Running Flow...")

        # Use the sequential_agent instance attribute assigned during init
        async for event in self.sequential_agent.run_async(ctx):
            logger.info(f"[{self.name}] Event from sequential Flow: {event.model_dump_json(indent=2, exclude_none=True)}")
            yield event

        logger.info(f"[{self.name}] Trip planner workflow completed.")

root_agent = TravelPlanAgent(
    name="travel_plan_agent",
    detail_plan=detail_plan,
    )
    
trip_plan = TripPlan(
    start_place="Pune",
    destination="Matheran",
    start_date="2026-01-01",
    end_date="2026-01-04",
    num_days=3,
    adults=3,
    children=1,
    budget_type="Standard",
    activities=["Sightseeing", "Relaxation"]
)
INITIAL_STATE = {"Trip Plan": trip_plan}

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
async def call_agent_async(user_input: TripPlan)-> str:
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

    current_session.state["Trip Plan"] = user_input
    logger.info(f"Updated session state Trip Plan to: {user_input.to_dict()}")

    content = types.Content(role='user', parts=[types.Part(text=f"Generate a travel plan: {json.dumps(user_input.to_dict())}")])
    events = runner.run_async(user_id=USER_ID, session_id=SESSION_ID, new_message=content)

    final_response = "No final response captured."
    async for event in events:
        if event.is_final_response() and event.content and event.content.parts:
            logger.info(f"Potential final response from [{event.author}]: {event.content.parts[0].text}")
            final_response = event.content.parts[0].text

    print("\n--- Agent Interaction Result ---")
    print("Agent Final Response: ", final_response)    
    print("-----------------------END-------------------\n")
    return final_response