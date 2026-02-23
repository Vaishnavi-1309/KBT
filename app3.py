import streamlit as st

st.title("Basic Calculator")

num1=st.number_input("Enter your first no :")
num2=st.number_input("Enter your second no :")

operation=st.selectbox("Choose operation" ,["Add","Sub","Mul","Div"])

if st.button("Calculate"):
    if operation=="Add":
       st.write( num1+num2)

    elif operation=="Sub":
        st.write(num1-num2)

    elif operation=="Mul":
        st.write(num1*num2)

    elif operation=="Div":
        if num2!=0:
            st.write(num1/num2)
        else:
            st.write("Cannot divide by zero")
