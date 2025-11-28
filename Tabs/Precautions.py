import streamlit as st
from PIL import Image

def app():
    st.snow()
    st.title("Breast Cancer Precautions")
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)
    st.subheader("What is Breast Cancer?")
    st.markdown(
    """<p style="font-size:18px;">
           Breast cancer is a malignancy that starts in the breast tissue, commonly in the milk ducts or glands. It can present as a lump, changes in breast size or shape, nipple discharge, or skin abnormalities. Risk factors include genetics, hormonal influences, lifestyle factors, and environmental exposures. Early detection through screening is crucial for successful treatment. Treatment options include surgery, radiation, chemotherapy, hormone therapy, and targeted therapy. With early detection and advances in treatment, survival rates have improved significantly.
        </p>
        
    """, unsafe_allow_html=True)
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)

    st.subheader("Symptoms of Breast Cancer")
    st.image("./images/Symptoms-of-Breast-Cancer.png")
    st.markdown(
    """<p style="font-size:18px;">
          Symptoms of breast cancer typically include the presence of a lump or mass in the breast or underarm area, changes in breast size or shape, nipple discharge (which may be bloody or clear), and skin changes such as dimpling, redness, or swelling. While these symptoms can vary from person to person, it's essential to be vigilant and consult a healthcare professional if any unusual changes are noticed. Early detection through regular breast self-exams, clinical breast exams by a healthcare provider, and screening mammograms can significantly improve the chances of successful treatment and outcomes. If any of these symptoms are experienced, seeking prompt medical attention for further evaluation and diagnosis is crucial.
        </p>
    """, unsafe_allow_html=True)
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)

    st.subheader("Stages for Cancer")
    st.markdown("""
    <b style="color:pink">Stage I</b>
    <p>The cancer is confined to the milk-producing glands (ducts).  
                   There are no signs or symptoms of disease on a mammogram.   </p>                  
   
                                 
    """ , unsafe_allow_html=True)
    st.markdown("""
    <b style="color:pink">Stage II</b>
    <p>The cancer has spread from the ducts into other parts of the breast,  
                    such as the fatty tissue underneath the skin and muscle. 
                    A small number of cells may be present in the nipple or areola.   </p>                  
   
                                 
    """ , unsafe_allow_html=True)
    st.markdown("""
    <b style="color:pink">Stage  III</b>
    <p>The cancer has invaded the surrounding tissue of the breast,   
                      including the fatty tissue underneath the skin and muscle,  
                      and may have also spread to the chest wall, arm, or other body areas.   
                      These tumors can grow large enough to press on nearby organs. </p>                  
   
                                 
    """ , unsafe_allow_html=True)

    
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)


    st.subheader("Precautions for Breast Cancer")
    st.image("./images/prevention.webp")
    st.markdown(
        """<b style="color:pink">  
             1.Maintain a Healthy Weight : 
           </b> 
           <p>
           Being overweight or obese increases the risk of breast cancer, especially after menopause. Aim to maintain a healthy weight through a balanced diet and regular exercise.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             2.Stay Physically Active 
           </b> 
           <p>
           Engage in regular physical activity, such as brisk walking, jogging, swimming, or cycling, for at least 30 minutes most days of the week.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             3.Limit Alcohol Consumption:
           </b> 
           <p>
           Limit alcohol intake to no more than one drink per day, as excessive alcohol consumption is associated with an increased risk of breast cancer.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             4.Eat a Healthy Diet:  
           </b> 
           <p>
           Focus on eating a diet rich in fruits, vegetables, whole grains, and lean proteins. Limit processed foods, sugary drinks, and red meat consumption.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             5.Breastfeed if Possible: 
           </b> 
           <p>
           If you have children, breastfeed them for as long as possible, as breastfeeding may lower the risk of breast cancer.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             6.Quit Smoking:  
           </b> 
           <p>
           If you smoke, quit smoking. Smoking is associated with an increased risk of breast cancer, especially in premenopausal women.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             7.Be Sun Safe: 
           </b> 
           <p>
           Limit exposure to environmental toxins, such as BPA and phthalates, and protect your skin from excessive sun exposure.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             8.Limit Hormone Therapy: 
           </b> 
           <p>
           If possible, avoid or limit the use of hormone replacement therapy (HRT) and birth control pills, as they may increase the risk of breast cancer.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             9.Know Your Risk Factors:  
           </b> 
           <p>
           Understand your personal and family medical history and discuss with your healthcare provider any factors that may increase your risk of breast cancer.
           </p> """ , unsafe_allow_html=True
    )
    st.markdown(
        """<b style="color:pink">  
             10.Regular Screening: 
           </b> 
           <p>
           Follow recommended guidelines for mammograms and clinical breast exams based on age and risk factors. Early detection through regular screening can significantly improve the chances of successful treatment and outcomes.
           </p> """ , unsafe_allow_html=True
    )


    
