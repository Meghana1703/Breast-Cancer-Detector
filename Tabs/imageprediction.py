# pythfrom pydoc import doc
# import tensorflow as tf
# from keras.models import load_model
# #In Keras, the models module contains functions and classes related to building, training, and loading models.

# from PIL import Image, ImageOps
# import numpy as np
# import streamlit as st
# import h5py

# def app():
#     image = Image.open('./doc.jpg')
#     st.image(image)
#     st.title("Image Detection")
#     st.markdown("""
#     <hr>
#     """,unsafe_allow_html=True)
#     # st.header("This prediction was made using Fine Needle Aspirate Images of sample patient data from the UCI Wisconsin dataset")
#     # st.text("Made by Tatap Perets (tatapperets@gmail.com)")
#     # Load the model
#     def teachable_machine_classification(img, keras_model):
#         model = load_model('./keras_model.h5')

        
#         data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)
#         # function from the NumPy library in Python that creates a new array object. np is an alias commonly used for NumPy.
#         image = img
#         size = (224, 224)
#         image = ImageOps.fit(image, size, Image.ANTIALIAS)  #this is to fit the image , size and crop
#         image_array = np.asarray(image)  # converts the input to an array
#         normalized_image_array = (image_array.astype(np.float32) / 127.0) - 1  
#         # Dividing by 127.0 is a common technique used for normalizing image data.

#         # performs normalization on the image_array, scaling the pixel values to a range of approximately [-1, 1], which is a common preprocessing step in machine learning tasks, especially for neural networks.

#         data[0] = normalized_image_array
#         prediction = model.predict(data)
#         print(prediction)
#         return np.argmax(prediction) # return position of the highest probability
#         #This line returns the index of the maximum value in the prediction array. This is often used when dealing with classification tasks where the model predicts class probabilities. np.argmax(prediction) retrieves the index of the highest probability, indicating the predicted class. returns the predicted class index based on the highest probability.


#     uploaded_file = st.file_uploader("Upload the FNA biopsied image ...", type=["png", "jpg", "jpeg"])
#     if uploaded_file is not None:
#         image = Image.open(uploaded_file)
#         st.image(image, caption='Uploaded image', use_column_width=True)
#         label = teachable_machine_classification(image, './keras_model.h5')
#         if label == 0:
#             st.success("The image is most likely benign")
#         else:
#             st.error("The image is most likely malignant")


import tensorflow as tf
from keras.models import load_model
#In Keras, the models module contains functions and classes related to building, training, and loading models.

from PIL import Image, ImageOps
import numpy as np
import streamlit as st
import h5py

def app():
    image = Image.open('./doc.jpg')
    st.image(image)
    st.title("Image Detection")
    st.markdown("""
    <hr>
    """,unsafe_allow_html=True)

    # Load the model and classify image
    def teachable_machine_classification(img, keras_model):
        model = load_model('./keras_model.h5')

        data = np.ndarray(shape=(1, 224, 224, 3), dtype=np.float32)

        image = img
        size = (224, 224)
        image = ImageOps.fit(image, size, Image.ANTIALIAS)
        image_array = np.asarray(image)
        normalized_image_array = (image_array.astype(np.float32) / 127.0) - 1

        data[0] = normalized_image_array
        prediction = model.predict(data)
        print(prediction)
        return np.argmax(prediction)

    uploaded_file = st.file_uploader("Upload the FNA biopsied image ...", type=["png", "jpg", "jpeg"])
    if uploaded_file is not None:
        image = Image.open(uploaded_file)
        st.image(image, caption='Uploaded image', use_column_width=True)
        label = teachable_machine_classification(image, './keras_model.h5')

        if label == 0:
            st.success("The image is most likely benign")
        else:
            st.error("The image is most likely malignant")
