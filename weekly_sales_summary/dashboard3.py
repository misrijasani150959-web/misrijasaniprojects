# used streamlit
# how to run streamlite run dashboard1.py
import streamlit as st 
# create a dataset 
import pandas as pd 
import statistics
import openpyxl
import plotly.express as px
# read excel file
df=pd.read_excel("Weekly_Sales_Summary.xlsx", engine="openpyxl", sheet_name="Sales Data")
total_sales=df["Sales"].sum()
# application dashboard titles 
st.title("Weekly Sales Summary dashboard 🚀📃")
# application text display
st.write("Welcome Sales Summary  Analysis Dashboard")
# display heading 
st.header("EMS Dashboard Analysis 💨🌟🏝")
# Display information 
st.success("Application successfully started")
# display a Numbers 
st.metric(
    label="Total Sales Revenue", 
    value=f"{total_sales}", 
    delta="10%"
)

# add a divider for all calculation
st.divider()
st.header("All statistics Calculations")
st.write(f"Total sum of Sales Revenue Per Week : {df["Sales"].sum()}")
st.write(f"Average  of Sales Per Week : {df["Sales"].mean()}")
st.write(f"Median of Sales per week : {df["Sales"].median()}")
st.write(f"Mode of Sales Per week : {statistics.mode(df["Sales"])}")
st.write(f"Standard derivation of Salary : {statistics.stdev(df["Sales"])}")

st.info("⚡ All Calculations are provided by Given dataset in Excel")

# display the tabular layout 
df1=pd.DataFrame(df)
st.divider()
st.header("Weekly Sales Analysis tabular look")
# display tables 
st.table(df1)

# display sales shared in chart 
st.subheader("Sales share weekly wised Data visualization")
pie_fig =px.pie(
    df1,
    names="Day",
    values="Sales", 
    hole=0.4, 
    title="share of weekly days wise sales"
)

st.plotly_chart(pie_fig,use_container_width=True)