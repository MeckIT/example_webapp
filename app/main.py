import streamlit as st

# Page configuration
st.set_page_config(
    page_title="My App",
    page_icon=":rocket:",  # You can also use an emoji or your own favicon
)

# Display the logo
st.image(
    "assets/logo_meckit_color.svg", width=150
)  # Place your logo in the data/ folder

# Welcome text
st.title("Welcome to my Streamlit application!")
st.write(
    """
    This is a minimal example with only a logo and some text.
    """
)
