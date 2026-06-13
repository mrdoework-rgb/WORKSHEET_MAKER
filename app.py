import streamlit as st
import io

# 1. Initialize Session State Variables
# It is best practice to initialize state variables at the very top of the script
# so they are guaranteed to exist before any widgets try to access them.
def initialize_state():
    if "year_group" not in st.session_state:
        st.session_state.year_group = "Year 7"
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "Normal"
    if "sec1_type" not in st.session_state:
        st.session_state.sec1_type = None
    if "sec1_desc" not in st.session_state:
        st.session_state.sec1_desc = ""

st.set_page_config(page_title="Worksheet Generator", layout="centered")
initialize_state()

st.title("Worksheet Generator")
st.markdown("Generate custom worksheets using Gemini.")

# --- Header Controls ---
col1, col2 = st.columns(2)

with col1:
    # We bind the widget directly to session state using the 'key' argument
    st.selectbox(
        "Select Year Group",
        options=["Year 7", "Year 8", "Year 9", "Year 10", "Year 11"],
        key="year_group" 
    )

with col2:
    st.select_slider(
        "Select Difficulty",
        options=["Easy", "Normal", "Hard"],
        key="difficulty"
    )

st.divider()

# --- Section 1 ---
st.header("Section 1")

# index=None ensures the dropdown starts blank. 
st.selectbox(
    "Content Type",
    options=["Comprehension Text", "Image", "Data"],
    index=None, 
    placeholder="Choose a content type...",
    key="sec1_type"
)

# Conditional logic: The text area only renders if a selection has been made
if st.session_state.sec1_type is not None:
    st.text_area(
        "Description",
        placeholder=f"Enter the {st.session_state.sec1_type.lower()} details here...",
        height=150,
        key="sec1_desc"
    )

st.divider()

# --- Generation Trigger ---
if st.button("Generate Worksheet", type="primary"):
    # You can now safely access all inputs via st.session_state
    if st.session_state.sec1_type is None or st.session_state.sec1_desc.strip() == "":
        st.error("Please complete Section 1 before generating.")
    else:
        st.info(f"Connecting to Gemini API...")
        st.write("Debug Data to send to Gemini:")
        st.json({
            "Year": st.session_state.year_group,
            "Difficulty": st.session_state.difficulty,
            "Section 1 Type": st.session_state.sec1_type,
            "Section 1 Content": st.session_state.sec1_desc
        })
        st.success("Worksheet generated successfully! (Placeholder)")
