import streamlit as st

def initialize_state():
    if "year_group" not in st.session_state:
        st.session_state.year_group = "Year 7"
    if "difficulty" not in st.session_state:
        st.session_state.difficulty = "Normal"
    # Track the total number of sections instead of hardcoding them
    if "num_sections" not in st.session_state:
        st.session_state.num_sections = 1

st.set_page_config(page_title="Worksheet Generator", layout="centered")
initialize_state()

st.title("Worksheet Generator")
st.markdown("Generate custom worksheets using Gemini.")

# --- Header Controls ---
col1, col2 = st.columns(2)

with col1:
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

# --- Dynamic Sections ---
content_options = [
    "Comprehension Text", 
    "Image", 
    "Data",
    "Comprehension questions", 
    "Summary Table"
]

# Iterate through the number of sections and generate the UI for each
for i in range(1, st.session_state.num_sections + 1):
    st.header(f"Section {i}")
    
    # Generate unique keys for each section's widgets
    type_key = f"sec_{i}_type"
    desc_key = f"sec_{i}_desc"
    
    # Initialize the keys for this specific section if they don't exist yet
    if type_key not in st.session_state:
        st.session_state[type_key] = None
    if desc_key not in st.session_state:
        st.session_state[desc_key] = ""

    st.selectbox(
        "Content Type",
        options=content_options,
        index=None if st.session_state[type_key] is None else content_options.index(st.session_state[type_key]),
        placeholder="Choose a content type...",
        key=type_key
    )

    # Conditional text area for the current section
    if st.session_state[type_key] is not None:
        st.text_area(
            "Description",
            placeholder=f"Enter the {st.session_state[type_key].lower()} details here...",
            height=150,
            key=desc_key
        )
    st.divider()

# --- Section Management Controls ---
# We use columns to position the Add Section and Generate buttons logically
ctrl_col1, ctrl_col2 = st.columns([1, 1])

with ctrl_col1:
    if st.button("➕ Add New Section"):
        st.session_state.num_sections += 1
        st.rerun() # Force an immediate UI refresh to display the new section

with ctrl_col2:
    if st.button("🚀 Generate Worksheet", type="primary"):
        # Validate that all visible sections are completed
        is_valid = True
        payload_data = []
        
        for i in range(1, st.session_state.num_sections + 1):
            s_type = st.session_state[f"sec_{i}_type"]
            s_desc = st.session_state[f"sec_{i}_desc"]
            
            if s_type is None or s_desc.strip() == "":
                st.error(f"Please complete Section {i} before generating.")
                is_valid = False
                break
            
            payload_data.append({"Section": i, "Type": s_type, "Content": s_desc})
            
        if is_valid:
            st.info("Connecting to Gemini API...")
            st.write("Debug: Payload assembled for Gemini:")
            st.json({
                "Context": {"Year": st.session_state.year_group, "Difficulty": st.session_state.difficulty},
                "Sections": payload_data
            })
