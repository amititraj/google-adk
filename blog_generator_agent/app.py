import streamlit as st
import time
import asyncio
from agent import call_agent_async
import json

st.set_page_config(page_title="ADK Blog Generator", page_icon="📝", layout="wide")

#st.title("Agentic Blog Generator1")

# Title with animation
st.markdown(
    """
    <style>
    @keyframes fadeIn {
        from {opacity: 0;}
        to {opacity: 1;}
    }
    .title {
        font-size: 40px;
        font-weight: bold;
        color: #2C3E50;
        text-align: center;
        animation: fadeIn 2s ease-in;
    }
    </style>
    <div class="title">🚀 AI Blog Creator</div>
    """,
    unsafe_allow_html=True
)


st.markdown("**Generate content for LinkedIn and Medium in parallel using Google ADK.**")

# Input
topic = st.text_input("Enter Topic:", "AI in Healthcare")

if st.button("Generate Blogs"):
    if not topic:
        st.warning("Please enter a topic.")
    else:
        try:
            with st.spinner("Agents are working... (Researching -> Generating)"):
                result = asyncio.run(call_agent_async(topic))   
                
                data = json.loads(result)

                linkedin = data.get("linkedin_post")
                medium = data.get("medium_post")                

                st.header("Generated LinkedIn Post")
                st.write(linkedin)

                st.header("Generated Medium Article")
                st.write(medium)                
                
                time.sleep(5)  
                st.success("Generation Complete!")
                    
        except Exception as e:
            st.error(f"An error occurred: {str(e)}")
