import streamlit as st
import plotly.graph_objects as go
import os
from modules.ingestion import extract_text_from_pdf, extract_text_from_url
from modules.classifier import classify_document, summarize_document
from modules.impact_analyzer import analyze_impact, analyze_timeline
from modules.risk_detector import detect_risks, get_pros_cons
from utils.pdf_export import generate_report

st.set_page_config(page_title="ERIA", layout="wide")

# Sidebar
with st.sidebar:
    st.title("⚖️ ERIA Dashboard")
    st.write("Education Regulation Impact Analyzer")
    uploader = st.file_uploader("Upload regulation PDF", type="pdf")
    url_input = st.text_input("Or paste a URL")
    analyze_btn = st.button("Analyze Document", width="stretch")

# Main Logic
if analyze_btn:
    if not uploader and not url_input:
        st.error("Please provide a PDF or a URL.")
    else:
        with st.spinner("Analyzing Regulation (Calling Gemini Agents)..."):
            # 1. Ingestion
            if uploader:
                try:
                    with open("temp.pdf", "wb") as f:
                        f.write(uploader.getbuffer())
                    text = extract_text_from_pdf("temp.pdf")
                finally:
                    if os.path.exists("temp.pdf"):
                        os.remove("temp.pdf")
            else:
                text = extract_text_from_url(url_input)

            # 2. Run All Analysis Functions
            # Note: For free tier, you might need time.sleep(10) between these!
            res = {}
            res['summary'] = summarize_document(text[:10000])
            res['classification'] = classify_document(text[:5000])
            res['impact'] = analyze_impact(text[:10000])
            res['timeline'] = analyze_timeline(text[:10000])
            res['risk'] = detect_risks(text[:10000])
            res['pros_cons'] = get_pros_cons(text[:10000])
            st.session_state["results"] = res

# Display Results from Session State
if "results" in st.session_state:
    res = st.session_state["results"]
    t1, t2, t3, t4, t5 = st.tabs(["Summary", "Stakeholders", "Timeline", "Risk", "Pros & Cons"])

    # Tab 1: Summary
    with t1:
        col_a, col_b = st.columns([3, 1])
        with col_a:
            summary_data = res.get('summary') or {}
            st.info(summary_data.get('summary', 'No summary available.'))
        with col_b:
            classification_data = res.get('classification') or {}
            st.metric("Category", classification_data.get('category', 'Other'))
            st.write("**Keywords:**")
            st.write(", ".join(classification_data.get('keywords', [])))

    # Tab 2: Stakeholders (Plotly Chart)
    with t2:
        st.subheader("Impact Visualization")
        impact_data = res.get('impact') or {}
        s_data = impact_data.get('stakeholders', [])
        colors = {'positive': 'green', 'negative': 'red', 'neutral': 'gray'}
        
        if s_data:
            fig = go.Figure(go.Bar(
                x=[s.get('group', 'Unknown') for s in s_data],
                y=[1] * len(s_data),
                marker_color=[colors.get(s.get('impact', 'neutral').lower(), 'gray') for s in s_data],
                text=[s.get('impact', 'neutral').upper() for s in s_data],
                hovertext=[s.get('reason', '') for s in s_data]
            ))
            fig.update_layout(yaxis_visible=False, height=300)
            st.plotly_chart(fig, use_container_width=True)
            
            for s in s_data:
                with st.expander(f"{s.get('group', 'Unknown')} ({s.get('impact', 'neutral')})"):
                    st.write(s.get('reason', ''))
        else:
            st.write("No stakeholder data available.")

    # Tab 3: Timeline
    with t3:
        st.subheader("Implementation Forecast")
        timeline_data = res.get('timeline') or {}
        c1, c2, c3 = st.columns(3)
        with c1:
            st.write("📅 **Short-term**")
            for b in timeline_data.get('short_term', []): st.write(f"- {b}")
        with c2:
            st.write("⏳ **Medium-term**")
            for b in timeline_data.get('medium_term', []): st.write(f"- {b}")
        with c3:
            st.write("🚀 **Long-term**")
            for b in timeline_data.get('long_term', []): st.write(f"- {b}")

    # Tab 4: Risk
    with t4:
        risk_data = res.get('risk') or {}
        level = risk_data.get('risk_level', 'Low').lower()
        if level == "high": st.error("🚨 HIGH RISK DETECTED")
        elif level == "medium": st.warning("⚠️ MEDIUM RISK")
        else: st.success("✅ LOW RISK")
        
        st.write("**Flagged Clauses:**")
        for clause in risk_data.get('flagged_clauses', []):
            st.write(f"- {clause}")

    # Tab 5: Pros & Cons
    with t5:
        p1, p2 = st.columns(2)
        pc_data = res.get('pros_cons') or {}
        with p1:
            st.success("### Pros")
            for p in pc_data.get('pros', []): st.write(f"👍 {p}")
        with p2:
            st.error("### Cons")
            for c in pc_data.get('cons', []): st.write(f"👎 {c}")

    # Export Button
    st.divider()
    pdf_bytes = generate_report(res)
    st.download_button("Download Report PDF", data=pdf_bytes, file_name="eria_report.pdf", mime="application/pdf")