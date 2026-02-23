import streamlit as st

st.markdown("""
<style>
            .stButton > button
            {
            background-color:red;
            color:white;
            border-radius:20%;
            }

</style>


""",unsafe_allow_html=True)
st.title("Registration Form")

name=st.text_input("Enter your name : ")
age=st.slider("Select your Age : ")
email=st.text_input("Enter your Email : ")
city=st.text_input("Enter your City : ")
dod=st.date_input("Enter your Date of Birth : ")

if st.button("Submit"):
    st.write("Registration Successful..!!")
      