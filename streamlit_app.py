
import streamlit as st
import pandas as pd
import plotly.express as px

df = pd.read_csv("results.csv")

st.title("QuickDraw GPT Evaluation Dashboard")

prompt_id = st.sidebar.selectbox("Prompt", sorted(df["prompt_id"].unique()))
input_mode = st.sidebar.selectbox("Input Mode", sorted(df["input_mode"].unique()))
filtered = df[(df["prompt_id"] == prompt_id) & (df["input_mode"] == input_mode)]

st.markdown(f"**Prompt:** `{prompt_id}` | **Mode:** `{input_mode}`")
st.markdown(f"**Samples:** {len(filtered)}")

cat_acc = filtered.groupby("category")["is_correct"].mean().reset_index()
fig = px.bar(cat_acc, x="category", y="is_correct", title="Accuracy by Category")
st.plotly_chart(fig)

if st.checkbox("Show Raw Table"):
    st.dataframe(filtered)
