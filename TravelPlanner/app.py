import streamlit as st
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# ----------------------------------
# Page Configuration
# ----------------------------------

st.set_page_config(
    page_title="🌍 AI Travel Planner",
    page_icon="🌍",
    layout="wide"
)

# ----------------------------------
# Sidebar
# ----------------------------------

with st.sidebar:

    st.title("🌍 AI Travel Planner")

    model = st.selectbox(
        "Choose Model",
        [
            "qwen2.5:7b",
            "qwen3.5:9b"
        ]
    )

    temperature = st.slider(
        "AI Creativity",
        min_value=0.0,
        max_value=1.5,
        value=0.6,
        step=0.1
    )

# ----------------------------------
# LLM
# ----------------------------------

llm = ChatOllama(
    model=model,
    temperature=temperature
)

parser = StrOutputParser()

# ----------------------------------
# Function to call AI
# ----------------------------------

def generate_response(template, country):

    prompt = ChatPromptTemplate.from_template(template)

    chain = prompt | llm | parser

    return chain.invoke(
        {
            "country": country
        }
    )

# ----------------------------------
# Main Page
# ----------------------------------

st.title("🌍 AI Travel Planner")

st.write("Plan your next vacation using a local AI model powered by LangChain + Ollama.")

country = st.text_input(
    "🌎 Enter Country"
)

if country:

    st.divider()

    col1, col2 = st.columns(2)

    # ----------------------------------
    # Overview
    # ----------------------------------

    with col1:

        if st.button("🌍 Country Overview"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
You are an expert travel guide.

Give a short overview of {country}.

Maximum 80 words.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    # ----------------------------------
    # Tourist Places
    # ----------------------------------

    with col2:

        if st.button("📍 Tourist Places"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
List the Top 5 tourist places in {country}.

Give one line about each place.

Maximum 120 words.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    # ----------------------------------

    col3, col4 = st.columns(2)

    with col3:

        if st.button("📅 Best Time"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
What is the best time to visit {country}?

Explain briefly.

Maximum 70 words.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    with col4:

        if st.button("🍜 Famous Foods"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
List 5 famous foods in {country}.

One line each.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    # ----------------------------------

    col5, col6 = st.columns(2)

    with col5:

        if st.button("💰 Budget"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
Estimate travel budget for {country}.

Mention:

Budget

Mid-range

Luxury

Maximum 100 words.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    with col6:

        if st.button("🛂 Visa Information"):

            with st.spinner("Generating..."):

                response = generate_response(
                    """
Explain visa information for Indian citizens visiting {country}.

Maximum 80 words.
                    """,
                    country
                )

            st.success("Done!")

            st.markdown(response)

    # ----------------------------------

    if st.button("⚠️ Travel Tips"):

        with st.spinner("Generating..."):

            response = generate_response(
                """
Give 10 useful travel tips for visiting {country}.

Use bullet points.

Maximum 120 words.
                """,
                country
            )

        st.success("Done!")

        st.markdown(response)