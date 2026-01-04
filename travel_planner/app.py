import streamlit as st
import time
import asyncio
import json
from datetime import datetime
from models import TripPlan
from agents import call_agent_async

# Page Config
st.set_page_config(page_title="Travel Planner", page_icon="✈️")

# --- Animated Title (runs only once) ---
if "title_animated" not in st.session_state:
    st.session_state.title_animated = False

if not st.session_state.title_animated:
    placeholder = st.empty()
    title_text = "Travel Planner Application"

    for frame in ["🌍", "🗺️", "🏖️", "✈️"]:
        placeholder.markdown(
            f"<h1 style='text-align:center;'>{frame} {title_text} {frame}</h1>",
            unsafe_allow_html=True
        )
        time.sleep(0.5)

    st.session_state.title_animated = True
else:
    st.markdown(
        "<h1 style='text-align:center;'>✈️ Travel Planner Application ✈️</h1>",
        unsafe_allow_html=True
    )

# --- Trip Details Section ---
st.header("Trip Details")

# 1. Trip start and destination
start_place = st.text_input("From (Starting Place)", placeholder="Enter your starting city")
destination = st.text_input("To (Destination)", placeholder="Enter your destination city")

# 2. Start and End Dates
col1, col2 = st.columns(2)
with col1:
    start_date = st.date_input("Start Date", datetime.today())
with col2:
    end_date = st.date_input("End Date", datetime.today())

# Calculate number of days (read-only)
if start_date and end_date:
    num_days = (end_date - start_date).days
    if num_days < 0:
        st.error("⚠️ End Date must be after Start Date")
    else:
        st.info(f"📅 Number of Days: {num_days} days")

# 3. Number of adults and children
col3, col4 = st.columns(2)
with col3:
    adults = st.number_input("Number of Adults", min_value=1, max_value=20, value=1)
with col4:
    children = st.number_input("Number of Children", min_value=0, max_value=20, value=0)

# 4. Budget type
budget_type = st.selectbox(
    "Budget Type",
    ["Economic", "Standard", "Luxury", "Custom"]
)

# 5. Additional details
st.header("Additional Preferences")

activities = st.multiselect(
    "Activities Interested In",
    ["Sightseeing", "Adventure Sports", "Cultural Tours", "Relaxation", "Shopping", "Food Exploration"]
)


# Submit button
if st.button("Submit Plan"):
    if not start_place or not destination:
        st.error("⚠️ Please fill in both starting place and destination.")
    elif num_days <= 0:
        st.error("⚠️ Please select valid dates.")
    else:
        plan = TripPlan( start_place=start_place, destination=destination, start_date=start_date, end_date=end_date, 
                        num_days=num_days, adults=adults, children=children, budget_type=budget_type, activities=activities )
        
        try:
            with st.spinner("Agents are working... (Researching -> Generating)"):
                st.markdown("### Generated Travel Itinerary")
                result = asyncio.run(call_agent_async(plan))                  

                data = json.loads(result)
                # Title
                st.title(data["title"])

                # Summary Section
                st.subheader("Trip Summary")
                st.write(f"**Duration:** {data['summary']['duration']}")
                st.write(f"**Travellers:** {data['summary']['travellers']}")
                st.write(f"**Budget Type:** {data['summary']['budget_type']}")
                st.write("**Activities:** " + ", ".join(data['summary']['activities']))

                # Daily Itinerary
                st.subheader("Daily Plan")
                for day in data["days"]:
                    st.markdown(f"### Day {day['day']} ({day['date']})")
                    
                    st.write("🌅 **Morning**")
                    for item in day["morning"]:
                        st.write(f"- {item}")
                    
                    st.write("🌞 **Afternoon**")
                    for item in day["afternoon"]:
                        st.write(f"- {item}")
                    
                    st.write("🌙 **Evening**")
                    for item in day["evening"]:
                        st.write(f"- {item}")
                    
                    st.markdown("---")

                
                time.sleep(5)  
                st.success("Generation Complete!")
                    
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")


        # interests_str = ", ".join(activities) if activities else "no specific interests"
        # trip_string = ( f"Plan a trip for me from {start_place} to {destination} " 
        #                f"between {start_date.strftime('%d %B %Y')} and {end_date.strftime('%d %B %Y')} " 
        #                f"with {adults} adult(s) and {children} child(ren), " f"focused on {interests_str}." )
        # st.write(trip_string)
        #st.success("✅ Travel Plan Submitted Successfully!")
        # st.write("### Summary of Your Trip")
        # st.write(f"**From:** {start_place}")
        # st.write(f"**To:** {destination}")
        # st.write(f"**Dates:** {start_date} → {end_date} ({num_days} days)")
        # st.write(f"**Travellers:** {adults} Adults, {children} Children")
        # st.write(f"**Budget Type:** {budget_type}")        
        # st.write(f"**Activities:** {', '.join(activities) if activities else 'None selected'}")
        
