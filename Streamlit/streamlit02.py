import streamlit as st
import pandas as pd
import numpy as np



st.title("Second day")

#Display Data
st.title("Display data")
data={
    "name":["Abrar","John","Nadur"],
    "city":["khayam","darghah","kewa"]
}
df = pd.DataFrame(data)
st.dataframe(df)

#charts in streamlit
st.title("Charts in streamlit")
data= pd.DataFrame(
    np.random.rand(20,3),
    columns=["A","B","C"]
)
st.line_chart(data)

#file upload
st.title("File Upload")
uploaded_file = st.file_uploader("Upload a csv file", type=["csv","xsls"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)
    st.write("preview of uploaded data")
    st.dataframe(df.head())

#containers
st.title("Containers")
with st.container():
    st.write("this is ex of container")
    st.write("useful for grouping")
st.write("this is example outside container")

#session state (imp)
st.title("Session state example")

if "counter" not in st.session_state:
    st.session_state.counter=0
if st.button("Insrease counter"):
    st.session_state.counter+=1
st.write("Countainer value:", st.session_state.counter)