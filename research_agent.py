
import os

from crewai import Agent, Task, Crew, Process, LLM

from tools import DuckDuckGoSearchTool


def create_research_crew(topic: str, groq_api_key: str):

    # Configure Groq LLM
    llm = LLM(
        model="groq/openai/gpt-oss-120b",
        api_key=groq_api_key,
        temperature=0.2,
        max_tokens=6000,
        timeout=180
    )

    # Initialize search tool
    search_tool = DuckDuckGoSearchTool()

    # Create one research agent
    researcher = Agent(
        role="Senior AI Research Analyst",

        goal=(
            "Conduct accurate, comprehensive and "
            "well-structured research on the given topic."
        ),

        backstory=(
            "You are an experienced research analyst. "
            "You specialize in collecting information "
            "from online sources, analyzing evidence, "
            "identifying important findings and writing "
            "professional research reports."
        ),

        llm=llm,

        tools=[search_tool],

        verbose=True,

        allow_delegation=False,

        max_iter=10
    )

    # Define the research task
    research_task = Task(

        description=f"""
        Conduct detailed research on the following topic:

        TOPIC: {topic}

        Your responsibilities:

        1. Understand the research topic.
        2. Identify important aspects and subtopics.
        3. Search the internet using the DuckDuckGo tool.
        4. Collect information from multiple relevant sources.
        5. Analyze and compare the collected information.
        6. Identify important facts, findings and trends.
        7. Mention limitations or conflicting information.
        8. Provide source URLs for factual claims.

        Write a professional research report using this structure:

        # Research Report: {topic}

        ## 1. Executive Summary
        Provide a concise overview.

        ## 2. Introduction
        Introduce the topic and its importance.

        ## 3. Background
        Explain relevant context.

        ## 4. Detailed Research and Analysis
        Discuss the major aspects of the topic.

        ## 5. Key Findings
        Present the most important discoveries.

        ## 6. Challenges and Limitations
        Discuss problems, uncertainties and limitations.

        ## 7. Future Perspectives
        Explain possible future developments.

        ## 8. Conclusion
        Summarize the research.

        ## 9. References
        List the actual URLs of the sources you consulted.

        IMPORTANT RULES:

        - Do not invent facts, statistics or references.
        - Do not invent URLs.
        - Use multiple independent sources where possible.
        - Distinguish verified facts from analysis.
        - If information is unavailable, clearly say so.
        - Do not claim that you accessed a source if you
          only received a search-result snippet.
        - Write in professional, understandable language.
        - Avoid unnecessary repetition.
        """,

        expected_output=(
            "A detailed Markdown research report with "
            "an executive summary, introduction, "
            "research analysis, findings, limitations, "
            "future perspectives, conclusion and "
            "clickable source URLs."
        ),

        agent=researcher
    )

    # Create a single-agent crew
    crew = Crew(

        agents=[researcher],

        tasks=[research_task],

        process=Process.sequential,

        verbose=True
    )

    return crew


def generate_research_report(topic: str, groq_api_key: str):

    crew = create_research_crew(topic, groq_api_key)

    result = crew.kickoff()

    return result.raw
