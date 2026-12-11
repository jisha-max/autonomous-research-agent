
import streamlit as st
from main import graph

# Page configuration
st.set_page_config(
    page_title="Autonomous Research Agent",
    page_icon="🤖",
    layout="wide"
)

# Application title
st.title("🤖 Autonomous Research Agent")

st.write(
    "Enter a research question and let AI plan, "
    "search the web, and generate a research summary."
)

st.divider()

# User input
question = st.text_input(
    "Enter your research question:",
    placeholder="Example: What is Agentic AI?"
)

# Generate button
if st.button("🚀 Start Research", type="primary"):

    if question.strip():

        initial_state = {
            "question": question,
            "plan": "",
            "research_results": [],
            "summary": ""
        }

        try:
            with st.spinner("AI agent is researching..."):

                result = graph.invoke(initial_state)

            st.success("Research completed successfully!")

            # Display research plan
            st.subheader("📋 Research Plan")
            st.markdown(result["plan"])

            st.divider()

            # Display search results
            st.subheader("🌐 Web Search Results")

            for item in result["research_results"]:
                with st.expander(item["title"]):
                    st.write(item["content"])
                    st.markdown(
                        f"[Read More]({item['url']})"
                    )

            st.divider()

            # Display final summary
            st.subheader("🧠 Final Research Summary")
            st.markdown(result["summary"])

        except Exception as e:
            st.error(f"An error occurred: {e}")

    else:
        st.warning("Please enter a research question.")
