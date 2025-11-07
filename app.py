import streamlit as st
import pandas as pd
import plotly.express as px
from analyze_github import analyze_github_profile

st.set_page_config(page_title="SkillMap", layout="wide")

# --- מבנה עמוד: תמונה + טקסט ---
col1, col2 = st.columns([1, 2])

with col1:
    st.image("background.png", use_container_width=True)

with col2:
    st.markdown(
        """
        <h1 style='text-align: right; direction: rtl;'>גלה את החוזקות שלך ונתח את פרופיל ה-GitHub שלך</h1>
        <p style='text-align: right; direction: rtl;'>כדי להתחיל, הזן את שם המשתמש שלך ב-GitHub:</p>
        """,
        unsafe_allow_html=True
    )

    username = st.text_input("שם המשתמש שלך:")

# --- כפתור ניתוח ---
if st.button("הצג ניתוח"):
    try:
        with st.spinner("טוען נתונים..."):
            results = analyze_github_profile(username)

        st.success("הניתוח הושלם בהצלחה! 🎯")

        # --- הצגת תוצאות בסיסיות ---
        st.write(f"👤 שם משתמש: **{results['שם משתמש']}**")
        st.write(f"📦 כמות ריפוזיטוריז: {results['כמות ריפוזיטוריז']}")
        st.write(f"⭐ ממוצע כוכבים: {results['ממוצע כוכבים']}")

        # --- גרף שפות עיקריות ---
        if results.get("שפות עיקריות"):
            st.markdown("### 🧠 מפת מיומנויות (שפות עיקריות):")
            lang_df = pd.DataFrame({
                "שפה": list(results["שפות עיקריות"].keys()),
                "כמות": list(results["שפות עיקריות"].values())
            })
            fig = px.pie(lang_df, names="שפה", values="כמות", title="שפות בפרופיל שלך")
            st.plotly_chart(fig, use_container_width=True)

        # --- מד חוזקות לפי תחום ---
        if results.get("מפת חוזקות"):
            st.markdown("### 💪 מד חוזקות לפי תחום:")
            strengths = pd.DataFrame({
                "תחום": list(results["מפת חוזקות"].keys()),
                "רמה": list(results["מפת חוזקות"].values())
            })
            radar = px.line_polar(strengths, r="רמה", theta="תחום", line_close=True,
                                  color_discrete_sequence=["#9C27B0"])
            radar.update_traces(fill='toself')
            st.plotly_chart(radar, use_container_width=True)

            # --- מפת מיומנויות דינמית ---
            st.markdown("### 🧭 מפת מיומנויות דינמית:")
            radar_dynamic = px.line_polar(
                strengths,
                r="רמה",
                theta="תחום",
                line_close=True,
                color_discrete_sequence=["#1E88E5"]
            )
            radar_dynamic.update_traces(fill='toself', opacity=0.7)
            radar_dynamic.update_layout(
                polar=dict(
                    radialaxis=dict(showticklabels=True, ticks='', range=[0, 100])
                ),
                showlegend=False
            )
            st.plotly_chart(radar_dynamic, use_container_width=True)

        # --- תובנות ---
        st.markdown("### 💡 תובנות:")
        for i, insight in enumerate(results["תובנות"], start=1):
            st.info(f"**{i}. {insight}**")

    except Exception as e:
        st.error(f"שגיאה במהלך הניתוח: {e}")
