import streamlit as st


#st.title("My first streamlit app")
#st.write("Hello welcome to my app")
#st.write("streamlit helps to build apps using python")

#Test and markdown display
st.title("Title")
st.header("Header")
st.subheader("Sub Header")
st.text("Text")

st.markdown("""
### Markdown support
you can write **Bold_text** *italic_text* and 
create list:
- Item 1
- Item 2
- Item 3
- Item 4
""")

#user input - text input
st.title("Lets learn user and text input")
name = st.text_input("Enter your name")

if name :
    st.write(f"Hello {name} welcome to my app")

# Sliders and number inputs
st.title("Interactive Sliders")
age =  st.slider("select your age", 0 ,100 ,25)
st.write(f" your age is {age}")

number=st.number_input("enter your number" ,min_value=0 ,max_value=100)
if number:
    st.write(f"ur no is {number}")

#Select button and Actions
st.title("Button Example")
if st.button("click me"):
    st.success("Entered successfuly")

# Select box and dropdown
st.title("Select box and dropdown")

player = st.selectbox("choose ur fav player ",
             ["Virat","Babar","Head","Root"])
st.write(f"you selected {player}")

#Sidebar layout
st.title("Sidebar")
st.sidebar.title("sidebar menu")
page = st.sidebar.selectbox("Choose a page",
                     ["Home page","About","Contact","Last page"])

st.write(f"you selected {page}")
if  st.sidebar.button("click"):
    st.success(f"selected {page}")

#column layout
st.title("Column layout")
col1,col2=st.columns(2)
with col1:
    st.header("Col 1")
    st.write("This is col 1")
with col2:
    st.header("Col 2")
    st.write("This is col 2")