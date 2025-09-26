import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.title("📊 AI Data Agent - Simple Version")

# Upload Excel file
uploaded_file = st.file_uploader("Upload your Excel file", type=["xlsx"])
if uploaded_file:
    # Load Excel into pandas
    df = pd.read_excel(uploaded_file)
    st.write("### Data Preview", df.head())

    # Ask user a question
    question = st.text_input("Ask a question about the data:")

    if question:
        q = question.lower()

        # Example queries
        if "total" in q and "sales" in df.columns:
            answer = df["Sales"].sum()
            st.success(f"✅ Total Sales = {answer}")

        elif "average" in q:
            answer = df.mean(numeric_only=True)
            st.write("✅ Averages:", answer)

        elif "max" in q or "highest" in q:
            answer = df.max(numeric_only=True)
            st.write("✅ Maximum values:", answer)

        elif "min" in q or "lowest" in q:
            answer = df.min(numeric_only=True)
            st.write("✅ Minimum values:", answer)

        elif "plot" in q:
            st.write("✅ Plotting first two numeric columns")
            num_cols = df.select_dtypes(include="number").columns
            if len(num_cols) >= 2:
                df.plot(kind="bar", x=num_cols[0], y=num_cols[1])
                st.pyplot(plt)
            else:
                st.warning("Not enough numeric columns to plot.")

        else:
            st.error("❌ Sorry, I don’t understand yet. Try: 'total sales', 'average', 'plot'")
