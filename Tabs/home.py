"""This modules contains data about home page"""

# Import necessary modules
import streamlit as st

def app():
    """This function create the home page"""
    
    # Add title to the home page
    st.snow()
    st.title("Breast Cancer Predictor")
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)

    # Add image to the home page
    st.image("./images/doc1.png")

    # Add brief description of your web app
    st.markdown(
    """<p style="font-size:20px;color:white">
            Substantial support for breast   cancer awareness and research funding has helped create advances in the diagnosis and treatment of breast cancer. Breast cancer survival rates have increased, and the number of deaths associated with this disease is steadily declining, largely due to factors such as earlier detection, a new personalized approach to treatment and a better understanding of the disease.
        </p>
    """, unsafe_allow_html=True)
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)

    st.markdown("""
    <b style="color:pink;font-size:30px">Accuracy of prediction: 
    </b>
    <p style="font-size:20px">Predicting breast cancer accurately is crucial for early detection and effective treatment. Various methods, including mammograms, genetic testing, and clinical examination, contribute to this prediction. While these methods have high accuracy rates, they're not infallible. Factors like false positives and false negatives can occur, emphasizing the importance of regular screenings and comprehensive evaluation by healthcare professionals. Advances in technology and research continue to enhance predictive accuracy, ultimately improving outcomes for individuals at risk of or affected by breast cancer.</p>
    """,unsafe_allow_html=True)
    
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)
    
    
    