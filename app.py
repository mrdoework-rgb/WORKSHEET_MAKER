import streamlit as st
import io
# from google import genai (Will be used later for the API call)
# from docx import Document (Will be used later for Word document creation)

# Configure the page layout to be wider, giving the side-by-side columns more breathing room
st.set_page_config(page_title="Worksheet Generator", layout="centered")

st.title("Worksheet Generator")
st.markdown("Generate custom worksheets using Gemini.")

# Create two columns of equal width for side-by-side positioning
col1, col2 = st.columns(2)

with col1:
    # Dropdown for Year 7 to Year 11
    year_group = st.selectbox(
        "Select Year Group",
        options=["Year 7", "Year 8", "Year 9", "Year 10", "Year 11"]
    )

with col2:
    # 3-position slider using discrete string options
    difficulty = st.select_slider(
        "Select Difficulty",
        options=["Easy", "Normal", "Hard"],
        value="Normal" # Sets the default position to the middle
    )

st.divider()

# Placeholder for the generation trigger
if st.button("Generate Worksheet", type="primary"):
    
    # 1. Gemini API call will go here using year_group and difficulty variables
    st.info(f"Connecting to Gemini API to generate a {difficulty} worksheet for {year_group}...")
    
    # 2. python-docx document creation will go here
    # Example placeholder mechanics for generating a downloadable file in memory:
    # doc = Document()
    # doc.add_heading(f'{year_group} Worksheet - {difficulty}', 0)
    # doc_buffer = io.BytesIO()
    # doc.save(doc_buffer)
    # doc_buffer.seek(0)
    
    st.success("Worksheet generated successfully! (Placeholder)")
    
    # 3. Streamlit download button for the resulting Word Document
    # st.download_button(
    #     label="Download Word Document",
    #     data=doc_buffer,
    #     file_name="worksheet.docx",
    #     mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document"
    # )
