# """This modules contains data about visualisation page"""

# # Import necessary modules
# import warnings
# import matplotlib.pyplot as plt
# import seaborn as sns
# '''from sklearn.metrics import plot_confusion_matrix'''
# from sklearn import tree
# import streamlit as st


# # Import necessary functions from web_functions
# from web_functions import train_model

# def app(df, X, y):
#     """This function create the visualisation page"""
    
#     # Remove the warnings
#     warnings.filterwarnings('ignore')
#    # st.set_option('deprecation.showPyplotGlobalUse', False)

#     # Set the page title
#     st.title("Visualise Some Demographics")
#     st.markdown("""
#     <hr>
#     """,unsafe_allow_html=True)

#     # Create a checkbox to show correlation heatmap
#     if st.checkbox("Show the correlation heatmap"):
#         st.subheader("Correlation Heatmap")

#         fig = plt.figure(figsize = (8, 6))
#         ax = sns.heatmap(df.iloc[:, 1:].corr(), annot = True)   # Creating an object of seaborn axis and storing it in 'ax' variable
#         bottom, top = ax.get_ylim()                             # Getting the top and bottom margin limits.
#         ax.set_ylim(bottom + 0.5, top - 0.5)                    # Increasing the bottom and decreasing the top margins respectively.
#         st.pyplot(fig)

#     if st.checkbox("fractal dimension vs perimeter"): 
#         sns.color_palette("rocket", as_cmap=True)
#         ax=sns.scatterplot(x="fractal_dimension_mean",y="perimeter_mean",data=df)
#         st.pyplot()
    
#     # if st.checkbox("concavity vs smoothness"):
#     #     sns.color_palette("winter", as_cmap=True)
#     #     ax=sns.scatterplot(x="concavity_mean",y="smoothness_mean",data=df)
#     #     st.pyplot()

#     if st.checkbox("Show Sample Results"):
#         safe = (df['diagnosis'] == 0).sum()
#         prone = (df['diagnosis'] == 1).sum()
#         data = [safe,prone]
#         labels = ['Safe', 'Prone']
#         colors = sns.color_palette('pastel')[0:7]
#         plt.pie(data, labels = labels, colors = colors, autopct='%.0f%%')
#         st.pyplot()

   

#     if st.checkbox("Plot Decision Tree"):
#         model, score = train_model(X, y)
#         # Export decision tree in dot format and store in 'dot_data' variable.
#         dot_data = tree.export_graphviz(
#             decision_tree=model, max_depth=3, out_file=None, filled=True, rounded=True,
#             feature_names=X.columns, class_names=['0', '1']
#         )
#         # Plot the decision tree using the 'graphviz_chart' function of the 'streamlit' module.
#         st.graphviz_chart(dot_data)

#     if st.checkbox("Convolutional  Neural Netwok"):
#         st.image("./images/vz.png")




"""This module contains the visualisation page."""

# Import necessary modules
import warnings
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn import tree
import streamlit as st

# Import the training function
from web_functions import train_model


def app(df, X, y):
    """This function creates the visualisation page."""

    # Remove warnings
    warnings.filterwarnings('ignore')

    # Page title
    st.title("Visualise Some Demographics")
    st.markdown("<hr>", unsafe_allow_html=True)

    # -------------------------------------------
    # 🔥 1. Correlation Heatmap
    # -------------------------------------------
    if st.checkbox("Show the correlation heatmap"):
        st.subheader("Correlation Heatmap")

        fig, ax = plt.subplots(figsize=(8, 6))
        sns.heatmap(df.iloc[:, 1:].corr(), annot=True, ax=ax)
        bottom, top = ax.get_ylim()
        ax.set_ylim(bottom + 0.5, top - 0.5)
        st.pyplot(fig)

    # -------------------------------------------
    # 🔥 2. Scatter Plot (Fractal Dimension vs Perimeter)
    # -------------------------------------------
    if st.checkbox("Fractal Dimension vs Perimeter"):
        st.subheader("Fractal Dimension vs Perimeter")

        fig, ax = plt.subplots(figsize=(7, 5))
        sns.scatterplot(
            x="fractal_dimension_mean",
            y="perimeter_mean",
            data=df,
            ax=ax,
            color="purple"
        )
        st.pyplot(fig)

    # -------------------------------------------
    # 🔥 3. Pie Chart (Safe vs Prone)
    # -------------------------------------------
    if st.checkbox("Show Sample Results"):
        st.subheader("Distribution of Diagnosis")

        safe = (df["diagnosis"] == 0).sum()
        prone = (df["diagnosis"] == 1).sum()

        fig, ax = plt.subplots()
        ax.pie(
            [safe, prone],
            labels=["Safe", "Prone"],
            autopct="%.0f%%",
            colors=sns.color_palette("pastel")
        )
        st.pyplot(fig)

    # -------------------------------------------
    # 🔥 4. Decision Tree Visualisation
    # -------------------------------------------
    if st.checkbox("Plot Decision Tree"):
        st.subheader("Decision Tree")

        model, score = train_model(X, y)

        dot_data = tree.export_graphviz(
            decision_tree=model,
            max_depth=3,
            out_file=None,
            filled=True,
            rounded=True,
            feature_names=X.columns,
            class_names=["0", "1"]
        )

        st.graphviz_chart(dot_data)

    # -------------------------------------------
    # 🔥 5. CNN Architecture Image
    # -------------------------------------------
    if st.checkbox("Convolutional Neural Network"):
        st.subheader("CNN Architecture")
        st.image("./images/vz.png", caption="CNN Model Structure")


