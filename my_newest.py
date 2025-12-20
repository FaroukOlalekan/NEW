import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("Gene Expression Dashboard")

# Upload CSV
file = st.file_uploader("Upload CSV file", type="csv")

if file is None:
    st.write("Upload a CSV with genes as rows and samples as columns.")
    st.write("Example: Gene,Sample1,Sample2")
    st.stop()

# Load data
df = pd.read_csv(file)

df = df.set_index("Gene")

st.write("Data preview")
st.dataframe(df)

# Select sample
sample = st.selectbox("Choose a sample", df.columns)

# Bar plot
st.write("Expression bar plot")
fig, ax = plt.subplots()
df[sample].plot(kind="bar", ax=ax)
ax.set_ylabel("Expression")
ax.set_xlabel("Gene")
st.pyplot(fig)

# Heatmap
st.write("Expression heatmap")
fig2, ax2 = plt.subplots()
ax2.imshow(df.values)
ax2.set_xticks(range(len(df.columns)))
ax2.set_xticklabels(df.columns, rotation=45)
ax2.set_yticks(range(len(df.index)))
ax2.set_yticklabels(df.index)
st.pyplot(fig2)