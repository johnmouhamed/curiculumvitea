import streamlit as st
st.title("mise en page")
st.header("application pour calculer la moyenne")
x = st.number_input("valeur de x")

y = st.number_input("valeur de y")
my = (x+y)/2

if st.button("OK"):
    st.info(my)
                