from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
import os
from dotenv import load_dotenv
import re
import json

load_dotenv()

def generate_search_queries(problem, methodology):
    """Generate optimal search queries for academic databases."""
    query_llm = ChatGroq(
        model="llama-3.3-70b-versatile",  # ✅ Correct
        temperature=0.7,
        api_key=os.getenv("GROQ_API_KEY")
    )
    
    prompt_template = """
    You are an academic research assistant. Given the problem and methodology below,
    generate 3 precise search query strings to find relevant academic papers that
    could validate or critique this approach.

    PROBLEM: {problem}
    METHODOLOGY: {methodology}

    Return ONLY a JSON array of query strings. Example: ["query 1", "query 2", "query 3"]
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | query_llm | StrOutputParser()
    
    try:
        queries_json = chain.invoke({
            "problem": problem,
            "methodology": methodology
        })
        match = re.search(r'\[.*\]', queries_json, re.DOTALL)
        if match:
            return json.loads(match.group())
        return ["machine learning", "AI", "research methodology"]
    except:
        return ["machine learning", "AI", "research methodology"]

def generate_analysis_report(problem, methodology, context):
    """Generate the final analysis report."""
    analysis_llm = ChatGroq(
        model="llama-3.3-70b-versatile",  # ← CHANGE THIS LINE TOO!
        temperature=0.3,
        api_key=os.getenv("GROQ_API_KEY")
    )
    
    prompt_template = """
    You are an expert academic researcher analyzing a proposed methodology.

    **PROBLEM TO SOLVE:** {problem}
    **PROPOSED METHODOLOGY:** {methodology}

    **CONTEXT FROM EXISTING RESEARCH:**
    {context}

    Provide a critical analysis addressing:
    1. **Novelty Assessment:** How novel is this approach? Cite specific similar works if found.
    2. **Plausibility Evaluation:** Does the methodology logically address the problem? What are its strengths?
    3. **Potential Challenges:** What weaknesses, limitations, or pitfalls should be considered?
    4. **Essential References:** List key papers that must be cited and discussed.

    Format your response with clear headings. Always cite sources using the provided context.
    """
    
    prompt = ChatPromptTemplate.from_template(prompt_template)
    chain = prompt | analysis_llm | StrOutputParser()
    
    report = chain.invoke({
        "problem": problem,
        "methodology": methodology,
        "context": context
    })
    
    return report