import streamlit as st
import os
from src.ingest import ingest_pdf, query_base_paper
from src.scholar_search import search_semantic_scholar, format_paper_results
from src.analyze import generate_search_queries, generate_analysis_report
from dotenv import load_dotenv
import tempfile

load_dotenv()

st.set_page_config(page_title="Methodology Validation Assistant", page_icon="📚", layout="wide")

st.markdown("""
<style>
.main-header {font-size: 3rem; color: #1f77b4;}
.report-box {background-color: #000000; padding: 20px; border-radius: 10px; margin: 10px 0;}
.stButton>button {background-color: #1f77b4; color: white; font-weight: bold;}
</style>
""", unsafe_allow_html=True)

st.markdown('<h1 class="main-header">🔍 Methodology Validation Assistant</h1>', unsafe_allow_html=True)
st.write("Upload your base paper, describe your problem and methodology, and get an academic validation report.")

with st.sidebar:
    st.header("📄 Upload Base Paper")
    uploaded_file = st.file_uploader("Choose a PDF file", type="pdf")
    
    if uploaded_file is not None:
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_file:
            tmp_file.write(uploaded_file.getvalue())
            tmp_path = tmp_file.name
        
        with st.spinner("Processing PDF..."):
            result = ingest_pdf(tmp_path)
            st.success(result)
        
        os.unlink(tmp_path)

with st.form("analysis_form"):
    st.header("📝 Describe Your Research")
    
    problem = st.text_area("Research Problem/Limitation to Solve:", placeholder="e.g., High computational cost...", height=100)
    methodology = st.text_area("Your Proposed Methodology:", placeholder="e.g., We propose a novel...", height=100)
    submitted = st.form_submit_button("🚀 Generate Validation Report")

if submitted and uploaded_file is not None:
    if not problem or not methodology:
        st.warning("Please fill in both fields.")
    else:
        with st.spinner("Analyzing your methodology..."):
            base_context = query_base_paper(problem)
            queries = generate_search_queries(problem, methodology)
            all_papers = []
            for query in queries:
                papers = search_semantic_scholar(query, limit=3)
                all_papers.extend(papers)
            
            scholar_context = format_paper_results(all_papers)
            full_context = f"BASE PAPER:\n{base_context}\n\nACADEMIC PAPERS:\n{scholar_context}"
            report = generate_analysis_report(problem, methodology, full_context)
            
            st.success("Analysis Complete!")
            st.subheader("📋 Generated Validation Report")
            st.markdown(f'<div class="report-box">{report}</div>', unsafe_allow_html=True)
            
            st.subheader("🔍 Academic Papers Found")
            for i, paper in enumerate(all_papers, 1):
                with st.expander(f"Paper {i}: {paper.get('title', 'No title')}"):
                    st.write(f"**Authors:** {', '.join([author['name'] for author in paper.get('authors', [])])}")
                    st.write(f"**Year:** {paper.get('year', 'N/A')}")
                    st.write(f"**Abstract:** {paper.get('abstract', 'No abstract')}")
                    st.write(f"**URL:** {paper.get('url', 'No URL')}")

elif submitted and uploaded_file is None:
    st.error("Please upload a base paper PDF first.")

with st.expander("ℹ️ How to use this tool"):
    st.markdown("""
    1. **Upload** your base paper
    2. **Describe** the research problem
    3. **Explain** your proposed methodology
    4. **Click** Generate Validation Report
    5. **Review** the AI-generated analysis
    """)