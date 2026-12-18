import streamlit as st

x = st.radio(
    label='Are you student?',
    options=['yes', 'no']
)
if x == 'yes':
    st.write("student")
else:
    st.write("Not student")