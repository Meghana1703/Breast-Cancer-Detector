"""This is the main module to run the app"""

# Importing the necessary Python modules.
import streamlit as st

# Import necessary functions from web_functions
from web_functions import load_data

# Import pages
from Tabs import home, data, Precautions, predict, visualise , imageprediction

# Configure the app
st.set_page_config(
    
    page_title = 'AI Driven Breast Cancer Diagnosis',
    layout = 'wide',
    initial_sidebar_state = 'auto' ,
    page_icon=":knot:"
)

# Dictionary for pages
Tabs = {
    "Home": home,
    "Precautions": Precautions,
    "Data Info": data,
    "Range Prediction": predict,
    "Image Prediction": imageprediction,
    "Visualisation": visualise
}

# Create a sidebar
# Add title to sidear
st.sidebar.title("Navigation")

# Create radio option to select the page
page = st.sidebar.radio("Pages", list(Tabs.keys()))

# Loading the dataset.
df, X, y = load_data()

# Call the app funciton of selected page to run
if page in ["Range Prediction", "Visualisation"]:
    Tabs[page].app(df, X, y)
elif (page == "Data Info"):
    Tabs[page].app(df)
elif (page == "Image Prediction"):
    Tabs[page].app()
else:
    Tabs[page].app()
