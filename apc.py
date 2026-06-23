import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

st.set_page_config(page_title="Data Forecasting Readiness Checker", layout="wide")

st.title("📊 Excel Data Forecasting Readiness Checker")

st.write("""
Upload an Excel file. The app will:
1. Detect all numerical columns.
2. Plot histograms for each numerical column.
3. Calculate Mean and Median.
4. Check if Mean and Median are approximately close.
5. Suggest whether the data may be suitable for forecasting.
""")

uploaded_file = st.file_uploader(
    "Upload Excel File",
    type=["xlsx", "xls"]
)

if uploaded_file:

    try:
        df = pd.read_excel(uploaded_file)

        st.subheader("Dataset Preview")
        st.dataframe(df.head())

        numeric_cols = df.select_dtypes(include=["number"]).columns

        if len(numeric_cols) == 0:
            st.warning("No numerical columns found.")
        else:

            st.subheader("Analysis Results")

            results = []

            for col in numeric_cols:

                data = df[col].dropna()

                mean_val = data.mean()
                median_val = data.median()

                # Percentage difference
                if mean_val != 0:
                    diff_percent = abs(mean_val - median_val) / abs(mean_val) * 100
                else:
                    diff_percent = 0

                forecast_ready = (
                    "✅ Suitable for Forecasting"
                    if diff_percent <= 10
                    else "⚠️ May Need Further Investigation"
                )

                results.append({
                    "Column": col,
                    "Mean": round(mean_val, 2),
                    "Median": round(median_val, 2),
                    "Difference (%)": round(diff_percent, 2),
                    "Assessment": forecast_ready
                })

                st.markdown(f"## {col}")

                fig, ax = plt.subplots(figsize=(6, 4))
                ax.hist(data, bins=15)
                ax.set_title(f"Histogram - {col}")
                ax.set_xlabel(col)
                ax.set_ylabel("Frequency")

                st.pyplot(fig)

                st.write(f"**Mean:** {mean_val:.2f}")
                st.write(f"**Median:** {median_val:.2f}")
                st.write(f"**Difference:** {diff_percent:.2f}%")
                st.write(f"**Assessment:** {forecast_ready}")

                st.divider()

            st.subheader("Summary Table")
            result_df = pd.DataFrame(results)
            st.dataframe(result_df, use_container_width=True)

    except Exception as e:
        st.error(f"Error reading file: {e}")
