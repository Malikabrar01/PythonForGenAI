what is streamlit?



How to use:
step1:- setup myenv 
step2:-install streamlit and import
step3:- run ur file using [streamlit run streamlito1.py]


Streamlit is a Python library for turning scripts into interactive web apps. You write ordinary Python, and Streamlit renders widgets, data, and charts in the browser. Each interaction reruns the script from top to bottom.

## Install and run

```bash
pip install streamlit
streamlit run app.py
```

A file named `app.py` is the entry point. Save changes and refresh the browser to see updates.

## Basic structure

```python
import streamlit as st

st.title("My First App")
st.write("Hello, Streamlit!")
```

`st.write()` is the general-purpose display function. It handles text, numbers, dataframes, charts, and more.

## Displaying text and data

```python
st.header("Section title")
st.subheader("Smaller heading")
st.markdown("**Bold**, *italic*, and `code`")
st.caption("Small helper text")
st.code("print('hello')", language="python")

st.dataframe(df)              # interactive table with sorting
st.table(df.head())           # static table
st.metric("Revenue", "₹42,000", "+8%")
```

`st.dataframe()` is better for larger datasets because users can scroll and sort. `st.table()` is for small, fixed tables.

## Input widgets

```python
name = st.text_input("Your name")
age = st.number_input("Age", min_value=0, max_value=120, value=25)
level = st.slider("Experience", 0, 10, 5)
choice = st.selectbox("Language", ["Python", "R", "Julia"])
agree = st.checkbox("I agree")
option = st.radio("Pick one", ["A", "B"])
clicked = st.button("Submit")
```

Widgets return their current value, so you can use them directly in later logic.

## Layout

```python
with st.sidebar:
    st.header("Controls")
    threshold = st.slider("Threshold", 0, 100, 50)

col1, col2 = st.columns(2)
with col1:
    st.write("Left side")
with col2:
    st.write("Right side")

tab1, tab2 = st.tabs(["Data", "Chart"])
with tab1:
    st.dataframe(df)
with tab2:
    st.line_chart(df)

with st.expander("See details"):
    st.write(df.describe())
```

Anything placed under `st.sidebar` appears in the left panel, keeping controls separate from main content.

## Session state

Streamlit reruns the whole script on every interaction. Use `st.session_state` to remember values between reruns.

```python
if "count" not in st.session_state:
    st.session_state.count = 0

if st.button("Increment"):
    st.session_state.count += 1

st.write("Count:", st.session_state.count)
```

Widgets with a `key` are automatically stored in session state.

```python
st.text_input("Your name", key="name")
st.write(st.session_state.name)
```

## Caching expensive work

```python
@st.cache_data
def load_data(path):
    return pd.read_csv(path)

df = load_data("sales.csv")
```

`@st.cache_data` avoids reloading or recomputing the same data on every rerun.

## Charts

```python
st.line_chart(df)
st.bar_chart(df)
st.area_chart(df)
st.scatter_chart(df, x="x", y="y")

import matplotlib.pyplot as plt
fig, ax = plt.subplots()
ax.plot(df["x"], df["y"])
st.pyplot(fig)
```

## File upload and download

```python
uploaded = st.file_uploader("Upload CSV", type="csv")
if uploaded:
    df = pd.read_csv(uploaded)
    st.dataframe(df)

st.download_button("Download CSV", df.to_csv(index=False), "data.csv")
```

## Complete example

```python
import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Sales Dashboard", layout="wide")
st.title("Sales Dashboard")

@st.cache_data
def get_data():
    dates = pd.date_range("2026-01-01", periods=100)
    return pd.DataFrame({
        "date": dates,
        "sales": np.random.randint(100, 1000, 100),
        "region": np.random.choice(["North", "South", "East", "West"], 100)
    })

df = get_data()

with st.sidebar:
    st.header("Filters")
    region = st.selectbox("Region", ["All"] + sorted(df["region"].unique()))
    min_sales = st.slider("Minimum sales", 0, 1000, 200)

filtered = df.copy()
if region != "All":
    filtered = filtered[filtered["region"] == region]
filtered = filtered[filtered["sales"] >= min_sales]

col1, col2, col3 = st.columns(3)
col1.metric("Rows", len(filtered))
col2.metric("Total sales", int(filtered["sales"].sum()))
col3.metric("Average", round(filtered["sales"].mean(), 1))

st.line_chart(filtered.set_index("date")["sales"])
st.dataframe(filtered, use_container_width=True)
```

This covers the core workflow: display content, collect input, organize layout, preserve state, cache data, and visualize results.