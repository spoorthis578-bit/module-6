import streamlit as st
import re
import pandas as pd
from collections import Counter

st.set_page_config(page_title="Cybersecurity Log Analyzer")

st.title("🔐 Cybersecurity Log Analyzer")
st.write("Detect suspicious login attempts and identify security risks.")

log_file = "auth.log"

failed_attempts = Counter()

with open(log_file, "r") as file:
    for line in file:
        if "Failed password" in line:
            match = re.search(r"from (\d+\.\d+\.\d+\.\d+)", line)
            if match:
                failed_attempts[match.group(1)] += 1

data = []

for ip, count in failed_attempts.items():
    risk = "HIGH" if count >= 3 else "LOW"

    data.append({
        "IP Address": ip,
        "Failed Attempts": count,
        "Risk Level": risk
    })

df = pd.DataFrame(data)

st.subheader("Security Analysis Results")

st.dataframe(df, use_container_width=True)

st.subheader("Risk Summary")

st.metric("Suspicious IP Addresses", len(df))
st.metric("High Risk IP Addresses", len(df[df["Risk Level"] == "HIGH"]))

st.download_button(
    "Download Security Report",
    df.to_csv(index=False),
    file_name="security_report.csv",
    mime="text/csv"
)

st.success("Security analysis completed successfully!")