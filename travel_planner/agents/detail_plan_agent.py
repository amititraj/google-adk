from google.adk.agents import LlmAgent
from google.adk.tools.google_search_tool import GoogleSearchTool
from crewai_tools import SerperDevTool
from google.adk.models.lite_llm import LiteLlm
import os

def get_github_model() -> LiteLlm:
    """Returns a LiteLlm instance configured for GitHub's GPT-4o model."""
    return LiteLlm(
        model="github//gpt-4.1", 
        api_key=os.getenv("GITHUB_API_KEY"),
        api_base="https://models.github.ai/inference/"
    )


serper_tool = SerperDevTool()
llm_model = get_github_model()

def search_web(query: str) -> str:
    """
    Search the internet for real-time information and news.
    Args:
        query: The search term to look up.
    """
    return serper_tool.run(search_query=query)

detail_plan = LlmAgent(
    name="DetailPlanAgent", 
    model=llm_model,    
    description="Agent to create detailed travel plans with real-time information.",
    instruction="""
    You are an itinerary generation assistant. 
    Given a TravelPlan object with the following fields:
    - start_place
    - destination
    - start_date
    - end_date
    - num_days
    - adults
    - children
    - budget_type
    - activities

    Generate a detailed day-by-day itinerary for the trip. 
    The itinerary should:
    1. Include the distance which need to be traveled from start_place to destination and time taken. Respect the trip 
    duration (number of days between start_date and end_date). Mention the weather conditions.
    2. Include activities from the TravelPlan.activities list, distributed across days with time slots.
    3. Suggest morning, afternoon, and evening plans for each day.
    4. Align recommendations with the budget_type (e.g., Economic → budget-friendly options, Luxury → premium experiences).
    5. Mention travel logistics (arrival, departure).
    6. Be written in a friendly, engaging style suitable for a travel planner app.

    Output format (JSON):
    {
        "title": "Itinerary for [start_place] → [destination]",
        "days": [
            {
            "day": 1,
            "date": "2025-12-29",
            "morning": ["10 am to 11 am activity 1", "11 am to 12:30 pm activity 2"],
            "afternoon": ["1:30 pm to 3:00 pm activity 3"],
            "evening": ["5 pm to 7 pm activity 4"]
            },
            ...
        ],
        "summary": {
            "duration": "2 days",
            "travellers": "3 adults, 1 child",
            "budget_type": "Economic",
            "activities": ["Sightseeing", "Relaxation", "Shopping"]
        }
    }
    """,
    tools=[search_web],
    output_key="trip_detail_plan",
)
