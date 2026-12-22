import streamlit as st
from components.ui import load_css
from utils.config import NAME

st.set_page_config(page_title=f"{NAME} | Data Analyst", page_icon="📊", layout="wide")
load_css()
pages = [st.Page(f"views/{f}.py", title=t, icon=i, default=f == "home") for f, t, i in [
    ("home", "Home", "🏠"), ("about", "About Me", "👤"), ("services", "Services", "🧰"),
    ("projects", "Projects", "📈"), ("analysis_studio", "Analysis Studio", "🧪"),
    ("contact", "Hire Me", "✉️")]]
page = st.navigation(pages)
st.sidebar.caption("Theme: ⋮ menu → Settings → Light or Dark")
page.run()
