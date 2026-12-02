
import streamlit as st


def footer_home():
    footer("#FFFFFF")


def footer_dashboard():
    footer("#000000")



def footer(text_color):
    st.markdown(
        f"""
<div style="
    margin-top: 3.5rem;
    padding: 0.5rem 0;
    display: flex;
    flex-direction: column;
    align-items: center;
    justify-content: center;
    gap: 3px;
    text-align: center;
">
    <div style="
        font-family: 'Climate Crisis', sans-serif;
        font-size: 1rem;
        color: {text_color};
        letter-spacing: 1px;
    ">
        SNAPCLASS
    </div>
    <div style="
        font-family: 'Outfit', sans-serif;
        font-size: 0.7rem;
        color: {text_color};
        opacity: 0.85;
    ">
        Smart Attendance. Smarter Classrooms.
    </div>
    <div style="
        font-family: 'Outfit', sans-serif;
        font-size: 0.65rem;
        color: {text_color};
        opacity: 0.7;
    ">
        © 2026 SnapClass · Built with ❤️
    </div>
</div>
        """,
        unsafe_allow_html=True
    )
