import streamlit as st
import json
import os

# Function to perform the lookup logic
def lookup_cutter(name, table):
    if not name: return ""
    
    clean_name = name.strip()
    first_char = clean_name[0].upper()
    
    # We try to find the longest matching prefix
    # e.g., for "Winsor", it checks "Winsor", then "Winso", then "Wins"...
    for i in range(len(clean_name), 0, -1):
        prefix = clean_name[:i]
        if prefix in table:
            return f"{first_char}{table[prefix]}"
            
    # Fallback to the first letter and a default if no prefix matches
    return f"{first_char}1" 

# --- UI Layout ---
st.set_page_config(page_title="Custom Cutter Generator", page_icon="📚")
st.title("📚 Professional Cutter Generator")

# Load the JSON data
if os.path.exists('cutter_table.json'):
    with open('cutter_table.json', 'r') as f:
        cutter_data = json.load(f)
    
    name_input = st.text_input("Author Name:", placeholder="e.g., Winsor or Wilson")

    if name_input:
        result = lookup_cutter(name_input, cutter_data)
        
        st.success("### Result")
        st.markdown(f"""
            <div style="background-color: #f0f2f6; padding: 20px; border-radius: 10px; text-align: center;">
                <h1 style="margin: 0; color: #1e88e5; font-family: monospace;">{result}</h1>
            </div>
        """, unsafe_allow_html=True)
        
        # Admin Debug Info
        with st.expander("See Lookup Details"):
            st.write(f"Input: {name_input}")
            st.write(f"Table Entries loaded: {len(cutter_data)}")
else:
    st.error("Missing `cutter_table.json`. Please create the file in the project directory.")