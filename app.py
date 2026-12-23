
import streamlit as st

from research_agent import generate_research_report


# Page configuration
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)


# Custom styling
st.markdown(
    """
    <style>
    .main-title {
        font-size: 38px;
        font-weight: bold;
        color: #2563eb;
    }

    .subtitle {
        font-size: 17px;
        color: #777;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# Application heading
st.markdown(
    '<p class="main-title">🔬 AI Research Agent</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="subtitle">'
    'An intelligent research assistant powered by '
    'CrewAI, Groq and DuckDuckGo.'
    '</p>',
    unsafe_allow_html=True
)


st.divider()


# Sidebar
with st.sidebar:

    st.title("About")

    st.write(
        """
        This application uses a single AI research
        agent to investigate topics and generate
        structured research reports.

        **Technologies**

        - CrewAI
        - Groq GPT-OSS-120B
        - DuckDuckGo
        - Streamlit
        """
    )

    st.divider()

    st.caption("AI Research Agent | 2026")


# Main interface
st.subheader("Start Your Research")

topic = st.text_area(
    "Enter your research topic",

    placeholder=(
        "Example: The impact of Artificial "
        "Intelligence on modern education"
    ),

    height=120
)


# Generate report button
if st.button(
    "🚀 Generate Research Report",
    type="primary",
    use_container_width=True
):

    if not topic.strip():

        st.warning(
            "Please enter a research topic first."
        )

    else:

        try:

            # Read Groq API key from Streamlit secrets
            groq_api_key = st.secrets["GROQ_API_KEY"]

            with st.spinner(
                "Researching your topic... "
                "This may take a few minutes."
            ):

                report = generate_research_report(
                    topic=topic.strip(),
                    groq_api_key=groq_api_key
                )

            if report:

                st.session_state["report"] = report
                st.session_state["topic"] = topic.strip()

                st.success(
                    "Your research report is ready!"
                )

            else:

                st.error(
                    "The agent returned an empty report."
                )

        except KeyError:

            st.error(
                "Groq API key is missing. "
                "Please configure GROQ_API_KEY "
                "in Streamlit secrets."
            )

        except Exception as e:

            st.error(
                f"Something went wrong: {str(e)}"
            )


# Display generated report
if "report" in st.session_state:

    st.divider()

    st.subheader(
        f"📄 Research Report: {st.session_state['topic']}"
    )

    st.markdown(st.session_state["report"])

    st.divider()

    # Download report
    st.download_button(

        label="⬇️ Download Research Report",

        data=st.session_state["report"],

        file_name="research_report.md",

        mime="text/markdown",

        use_container_width=True
    )
