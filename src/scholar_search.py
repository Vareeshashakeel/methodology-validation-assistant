import requests

def search_semantic_scholar(query, limit=5):
    """Search Semantic Scholar for academic papers."""
    url = "https://api.semanticscholar.org/graph/v1/paper/search"
    params = {
        'query': query,
        'fields': 'title,abstract,url,year,authors',
        'limit': limit
    }
    
    try:
        response = requests.get(url, params=params)
        response.raise_for_status()
        data = response.json()
        return data.get('data', [])
    except Exception as e:
        print(f"Error searching Semantic Scholar: {e}")
        return []

def format_paper_results(papers):
    """Format paper results into a readable string."""
    formatted_text = ""
    for i, paper in enumerate(papers, 1):
        authors = ", ".join([author['name'] for author in paper.get('authors', [])])
        formatted_text += f"""
[{i}] {paper.get('title', 'No title')}
Authors: {authors}
Year: {paper.get('year', 'N/A')}
Abstract: {paper.get('abstract', 'No abstract available')}
URL: {paper.get('url', 'No URL')}
"""
    return formatted_text