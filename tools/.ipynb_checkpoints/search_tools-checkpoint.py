"""
Search tools for arXiv, Tavily, and Wikipedia.
"""
def arxiv_search_tool(query, max_results=5):
    """
    Search arXiv for academic papers.
    Returns a list of dicts: {title, authors, year, url}.
    """
    try:
        import arxiv
        results = []
        search = arxiv.Search(
            query=query,
            max_results=max_results,
            sort_by=arxiv.SortCriterion.SubmittedDate
        )
        for paper in search.results():
            results.append({
                "title": paper.title,
                "authors": [a.name for a in paper.authors],
                "year": paper.published.year,
                "url": paper.entry_id
            })
        return results
    except Exception as e:
        print(f"[arXiv search error]: {e}")
        return []


def tavily_search_tool(query, max_results=5, include_images=False):
    """Search web using Tavily API."""
    try:
        import research_tools
        return research_tools.tavily_search_tool(query, max_results, include_images)
    except:
        return []

def wikipedia_search_tool(query, max_results=3):
    """Search Wikipedia."""
    try:
        import research_tools
        return research_tools.wikipedia_search_tool(query, max_results)
    except:
        return []

