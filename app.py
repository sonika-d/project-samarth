import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
from qa_engine import parse_question, answer_compare_rainfall_and_top_crops, answer_highest_lowest_district
from utils import init_cache

# 💡 Styling for better visuals
plt.style.use('seaborn-v0_8-whitegrid')
st.set_page_config(page_title="Project Samarth – Agri×Climate Q&A", layout="wide")

# Initialize local cache
init_cache()

# 🌟 Top Banner
st.markdown("""
    <div style="
        background-color:#004d40;
        padding: 18px;
        border-radius: 12px;
        text-align: center;
        color: white;
        font-family: 'Trebuchet MS';
        margin-bottom: 20px;">
        <h1>🌾 Project Samarth</h1>
        <h4>Intelligent Q&A over India’s Agriculture and Climate Data</h4>
        <p>Built by <b>Sonika Duvvuru</b> | Data Science Track | Build for Bharat Fellowship 2026</p>
    </div>
""", unsafe_allow_html=True)

st.caption("Empowering policy decisions using open government data – Agriculture × Climate × Insight.")

# Default example question
default_q = "Compare the average annual rainfall in Karnataka and Telangana for the last 5 years, and list the top 3 cereals in each."
q = st.text_input("💬 Ask a question", value=default_q)

# Run button
if st.button("Answer"):
    parsed = parse_question(q)
    st.subheader("🧩 Parsed Intent")
    st.json(parsed)

    # -------------------------------
    # Case 1: Rainfall + Top Crops
    # -------------------------------
    if "compare" in q.lower() and "rainfall" in q.lower() and len(parsed["states"]) >= 2:
        s1, s2 = parsed["states"][:2]
        crop_type = parsed["crop_type"] or "cereals"
        ans = answer_compare_rainfall_and_top_crops(s1, s2, parsed["years"], crop_type, parsed["topm"])

        st.subheader("📊 Answer")
        st.write(f"**Average annual rainfall (last {parsed['years']} years):** {s1}: {ans['avg_rainfall'][s1]} mm; {s2}: {ans['avg_rainfall'][s2]} mm.")
        st.write(f"**Top {parsed['topm']} {crop_type} by production (total over period):**")

        # Data tables for each state
        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"**{s1} – Top {parsed['topm']}**")
            st.dataframe(ans["top_crops"][s1], use_container_width=True)
        with c2:
            st.markdown(f"**{s2} – Top {parsed['topm']}**")
            st.dataframe(ans["top_crops"][s2], use_container_width=True)

        # 🌧️ Plot rainfall trends
        r1 = ans["tables"]["rainfall_" + s1]
        r2 = ans["tables"]["rainfall_" + s2]

        fig1, ax = plt.subplots()
        ax.plot(r1["year"], r1["rainfall_mm"], marker="o", linewidth=2, label=s1)
        ax.plot(r2["year"], r2["rainfall_mm"], marker="o", linewidth=2, label=s2)
        ax.set_xlabel("Year")
        ax.set_ylabel("Rainfall (mm)")
        ax.set_title("Average Annual Rainfall Comparison")
        ax.legend()
        st.pyplot(fig1)

        # 🌾 Plot Top Crops as bar charts
        st.subheader("🌾 Top Crop Production Comparison")
        c1, c2 = st.columns(2)

        with c1:
            fig2, ax2 = plt.subplots()
            df1 = ans["top_crops"][s1]
            ax2.bar(df1["crop"], df1["production_tonnes"], color="#2e7d32")
            ax2.set_title(f"{s1} – Top {parsed['topm']} Crops")
            ax2.set_xlabel("Crop")
            ax2.set_ylabel("Production (tonnes)")
            st.pyplot(fig2)

        with c2:
            fig3, ax3 = plt.subplots()
            df2 = ans["top_crops"][s2]
            ax3.bar(df2["crop"], df2["production_tonnes"], color="#ff9800")
            ax3.set_title(f"{s2} – Top {parsed['topm']} Crops")
            ax3.set_xlabel("Crop")
            ax3.set_ylabel("Production (tonnes)")
            st.pyplot(fig3)

        # Citations
        st.subheader("📚 Citations")
        for c in ans["citations"]:
            st.write(f"• {c['title']} — {c['url']}")

    # -------------------------------
    # Case 2: Highest vs Lowest District
    # -------------------------------
    elif "highest" in q.lower() and "lowest" in q.lower() and parsed["states"] and parsed["specific_crop"]:
        s1, s2 = parsed["states"][:2] if len(parsed["states"]) >= 2 else (parsed["states"][0], parsed["states"][0])
        crop = parsed["specific_crop"]
        ans = answer_highest_lowest_district(s1, s2, crop)

        st.subheader("📊 Answer")
        st.write(f"Latest Years: {s1}: {ans['latest_years'][s1]}, {s2}: {ans['latest_years'][s2]}")

        c1, c2 = st.columns(2)
        with c1:
            st.markdown(f"**Highest {crop.title()} district in {s1}**")
            st.dataframe(ans["highest_" + s1], use_container_width=True)
        with c2:
            st.markdown(f"**Lowest {crop.title()} district in {s2}**")
            st.dataframe(ans["lowest_" + s2], use_container_width=True)

        st.subheader("📚 Citations")
        for c in ans["citations"]:
            st.write(f"• {c['title']} — {c['url']}")

    # -------------------------------
    # Case 3: Unmatched Question
    # -------------------------------
    else:
        st.info("ℹ️ This question isn't matched to a built-in pattern yet. Try the sample prompt or extend `qa_engine.py`.")
