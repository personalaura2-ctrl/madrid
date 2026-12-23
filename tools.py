
from crewai.tools import BaseTool
from pydantic import BaseModel, Field
from ddgs import DDGS


class SearchInput(BaseModel):
    query: str = Field(
        description="The research query to search on the internet."
    )


class DuckDuckGoSearchTool(BaseTool):
    name: str = "DuckDuckGo Web Search"

    description: str = (
        "Search the internet using DuckDuckGo. "
        "Returns relevant web page titles, URLs and snippets."
    )

    args_schema: type[BaseModel] = SearchInput

    def _run(self, query: str) -> str:

        try:
            with DDGS() as ddgs:

                results = list(
                    ddgs.text(
                        query,
                        max_results=5
                    )
                )

            if not results:
                return "No search results were found."

            formatted_results = []

            for index, result in enumerate(results, start=1):

                title = result.get("title", "No title")
                url = result.get("href", "")
                snippet = result.get("body", "No description")

                formatted_results.append(
                    f"""
                    Source {index}
                    Title: {title}
                    URL: {url}
                    Information: {snippet}
                    """
                )

            return "\n".join(formatted_results)

        except Exception as e:

            return f"Search error: {str(e)}"
