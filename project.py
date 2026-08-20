
# import plotly.io as pio
# pio.renderers.default = 'notebook_connected'
import plotly.express as px
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import streamlit as st
import datetime as dt
import plotly.graph_objects as go

st.set_page_config(page_title="Project Of Thiri Aung",layout="wide")

df=pd.read_excel("Delinquency_prediction_dataset(ForProject).xlsx")
df=df.fillna(0)

##############    ######################     ###########################
# title ပြ
st.markdown(
    '<h1 style="color:#800080;">🕸️ Customer Insight Dashboard 🕸️</h1>',
    unsafe_allow_html=True
)

# st.markdown("#")
##############    ######################     ###########################
st.sidebar.header('Filter Here:')

myselect_loc=st.sidebar.multiselect(
    "Select Location:",
    options=df["Location"].unique(),
    default=df["Location"].unique()[:3]
)
myselect_emp=st.sidebar.multiselect(
    "Select Employment:",
    options=df["Employment_Status"].unique(),
    default=df["Employment_Status"].unique()[:3]
)

myselect_cardType=st.sidebar.multiselect(
    "Select Credit_Card_Type:",
    options=df["Credit_Card_Type"].unique(),
    default=df["Credit_Card_Type"].unique()[:3]
)
##############    ######################     ###########################
# card သုံးခုပြ
total_customer=df['Customer_ID'].nunique()
total_income=df["Income"].sum()
avg_credit_score=df['Credit_Score'].mean()
avg_income=df['Income'].mean()
avg_loan_balance=df["Loan_Balance"].mean()

first,second=st.columns(2)
st.markdown("<br>", unsafe_allow_html=True)
left_column,center_column,right_column=st.columns(3)
with first:    
    st.markdown(
        f'''
        <div style="
         background-color: #FFFFFF;
        border: 1px solid #E5E7EB;
        border-radius: 15px;
        padding: 10px;
        margin: 5px;
        box-shadow: 0 4px 12px rgba(0,0,0,0.08);
        ">
            <h4 style="color:green;">Total Customers :</h4>
            <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">{total_customer}</p>
        </div>
        ''',
        unsafe_allow_html=True
    )
with second:    
    st.markdown(
    f'''
    <div style="
             background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 15px;
            padding: 10px;
            margin: 5px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            ">
        <h4 style="color:green;">Total Income:</h4>
        <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">US $ {total_income:,.2f}</p>
    </div>
    ''',
    unsafe_allow_html=True
)
with left_column:
    st.markdown(
    f'''
    <div style="
             background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 15px;
            padding: 10px;
            margin: 5px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            ">
        <h4 style="color:green;">Average Income:</h4>
        <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">US $ {avg_income:,.2f}</p>
    </div>
    ''',
    unsafe_allow_html=True
    )
with center_column:
    st.markdown(
    f'''
    <div style="
             background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 15px;
            padding: 10px;
            margin: 5px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            ">
        <h4 style="color:green;">Average Loan Balance:</h4>
        <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">US $ {avg_loan_balance:,.2f}</p>
    </div>
    ''',
    unsafe_allow_html=True
    )
with right_column:
    st.markdown(
    f'''
    <div style="
             background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 15px;
            padding: 10px;
            margin: 5px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            ">
        <h4 style="color:green;">Average Credit Score:</h4>
        <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">{avg_credit_score:,.2f} Points</p>
    </div>
    ''',
    unsafe_allow_html=True
    )
##############    ######################     ###########################
# chart တွေအတွက်က ဒီကစ 

df_select=df.query("Location==@myselect_loc and Employment_Status==@myselect_emp and Credit_Card_Type==@myselect_cardType")
st.markdown("<br>", unsafe_allow_html=True)

##############    ######################     ###########################
#customer_by_location , #customers_by_Employment_Status

cus_by_loc=df_select.groupby("Location")["Customer_ID"].size()
# st.write(cus_by_loc)
fig_cus_by_loc=px.bar(
cus_by_loc,
x=cus_by_loc.index,
y=cus_by_loc.values, 
color=cus_by_loc.index,
color_discrete_sequence=px.colors.qualitative.Set2,     
orientation="v",
labels={
        "x": "Location",
        "y": "Number of Customers"
    },
title="<b>Customers By Location</b>"
)
cus_by_emp=df_select.groupby("Employment_Status")["Customer_ID"].size()
# st.write(cus_by_loc)
fig_cus_by_emp=px.line(
cus_by_emp,
x=cus_by_emp.index,
y=cus_by_emp.values,       
# orientation="v",
labels={
        "x": "Employment_Status",
        "y": "Number of Customers"
    },
title="<b>Customers By Employment</b>"
)
cus_by_card=df_select.groupby("Credit_Card_Type")["Customer_ID"].size()
# st.write(cus_by_card)
fig_cus_by_card = px.scatter(
    x=cus_by_card.index,
    y=cus_by_card.values,
    size=cus_by_card.values,      # Bubble အရွယ်အစား
    text=cus_by_card.index,       # Bubble ပေါ်မှာ Card Type ပြမယ်
    color=cus_by_card.index,
    title="<b>Customers By Card Type</b>",
    orientation="v",
    labels={
        "x": "Card Type",
        "y": "Number of Customers"
    },
    size_max=60,    
)
# fig_cus_by_card.update_xaxes(
#     tickmode="array",
#     tickvals=cus_by_card.values,
#     ticktext=cus_by_card.values,
#     tickangle=-45
# )
a,b=st.columns(2)
a.plotly_chart(fig_cus_by_loc,use_container_width=True)
b.plotly_chart(fig_cus_by_emp,use_container_width=True)

##############    ######################     ###########################
#Customer_by_Credit_Card_Type 

st.plotly_chart(fig_cus_by_card,use_container_width=True)
##############    ######################     ###########################
#Credit Score Distribution & Credit Utilization Distribution
fig_credit_score=px.box(
    df,
    x="Credit_Score",
    title="Credit Score Distribution"
)
df_select["Utilization_Level"] = pd.cut(
    df_select["Credit_Utilization"],
    bins=[0, 0.3, 0.5, 0.7, 1, float("inf")],
    labels=["Low", "Medium", "High", "Very High", "Extreme"]
)

fig_credit_util = px.histogram(
    df_select,
    x="Credit_Utilization",
    nbins=30,
    color="Utilization_Level",
    title="Credit Utilization Distribution",
    color_discrete_sequence=px.colors.qualitative.Set2
)
a,b=st.columns(2)
a.plotly_chart(fig_credit_score,use_container_width=True)
b.plotly_chart(fig_credit_util,use_container_width=True)
##############    ######################     ###########################
#Credit_Score Vs Income
fig_cd_score_income=px.scatter(
    x=df_select["Credit_Score"],
    y=df_select["Income"],
    color=df_select["Employment_Status"],
    title="Credit_Score Vs Income"
)
st.plotly_chart(fig_cd_score_income,use_container_width=True)

##############    ######################     ###########################
#Loan Balance by Location  #DTI by employment 
loan_by_loc=df_select.groupby("Location")["Loan_Balance"].sum()
dti_by_emp=df_select.groupby("Employment_Status")["Debt_to_Income_Ratio"].mean()
fig_loan_by_loc=px.bar(
    x=loan_by_loc.index,
    y=loan_by_loc.values,
    color=loan_by_loc.index,
    title="Loan Balance by Location"
)
fig_dti_by_emp=px.pie(
    values=dti_by_emp.values,
    names=dti_by_emp.index,
    title="DTI by Employment"
)
c,d=st.columns(2)
c.plotly_chart(fig_loan_by_loc,use_container_width=True)
d.plotly_chart(fig_dti_by_emp,use_container_width=True)

##############    ######################     ###########################
# Credit Score vs DTI

dti_avg=df_select["Debt_to_Income_Ratio"].mean()
# st.write(dti_avg)
df_select["DTI_gp"] = pd.cut(
    df_select["Debt_to_Income_Ratio"],
    bins=[0, 0.20, 0.36, 0.43, float("inf")],
    labels=["Low Risk", "Moderate", "Elevated", "High Risk"]
)
fig_dti_gp_by_credit = px.box(
    df_select,
    x="DTI_gp",
    y="Credit_Score",
    color="DTI_gp",
    title="Credit Score by DTI Group"
)

st.plotly_chart(fig_dti_gp_by_credit, use_container_width=True)

##############    ######################     ###########################
#Delinquent_Account          #Average Missed Payment
# da_count_total = len(df_select)
# st.write(da_count_total)
# da_counts=df_select["Delinquent_Account"].value_counts()/da_count_total*100
# st.write(da_counts)

avg_miss_payment=df_select["Missed_Payments"].mean()
df_cus_by_deli_rate=df_select.groupby(df_select["Delinquent_Account"])["Customer_ID"].size()
# st.write(df_cus_by_deli_rate)
e,f=st.columns(2)
fig_cus_by_deli_rate=px.bar(
    x=["Not Deliquent","Deliquent"],
    y=df_cus_by_deli_rate.values,
    title="Customer By Deliquent Account",
    color=df_cus_by_deli_rate.index
)
with e:
    st.markdown("<div style='padding-top: 80px;'>", unsafe_allow_html=True)    
    st.write("<strong>Customer By Deliquent Account Table</strong>", unsafe_allow_html=True)   
    st.write(df_cus_by_deli_rate)
    st.markdown(
            f'''
            <div style="
             background-color: #FFFFFF;
            border: 1px solid #E5E7EB;
            border-radius: 15px;
            padding: 10px;
            margin: 5px;
            box-shadow: 0 4px 12px rgba(0,0,0,0.08);
            ">
                <h4 style="color:green;">Average Missed Payments :</h4>
                <p style="font-size:24px;font-weight:bold;text-align:center;font-size:1.7rem;">{avg_miss_payment}</p>
            </div>
            ''',
            unsafe_allow_html=True
        )
    st.markdown("</div>", unsafe_allow_html=True)
with f:
    st.plotly_chart(fig_cus_by_deli_rate,use_container_width=True)

##############    ######################     ###########################
#On-time / Late / Missed %
month_cols = [f"Month_{i}" for i in range(1, 7)]

result = (
    df_select.melt(id_vars="Customer_ID", value_vars=month_cols, value_name="Status")
      .groupby(["Customer_ID", "Status"])
      .size()
      .unstack(fill_value=0)
)

# df_result=result.agg(late_percent=("Late","mean"),missed_percent=("Missed","mean"),on_time_percent=("On-time","mean"))
# #.agg(Copies=("copies","sum"),Quantity=("qty","sum")).reset_index()
# #Late, Missed, On-time
# st.write(df_result)
result["total"]=result["Late"]+result["Missed"]+result["On-time"]
result["Late%"]=result["Late"]/result["total"]*100
result["Missed%"]=result["Missed"]/result["total"]*100
result["On-time%"]=result["On-time"]/result["total"]*100
st.write("<h4 style='text-align:center;'>Customer Payment Behavior Table<h4>",unsafe_allow_html=True)
st.dataframe(
    result,
    use_container_width=True,
    height=210
)

fig = px.box(
    result,
    y=["Late%", "Missed%", "On-time%"],
    title="Customer Payment Behavior"
)

st.plotly_chart(fig, use_container_width=True)

##############    ######################     ###########################
#Monthly payment trend
#forMonth_1
late_sum_1 = (df_select["Month_1"] == "Late").sum()
missed_sum_1 = (df_select["Month_1"] == "Missed").sum()
ontime_sum_1= (df_select["Month_1"] == "On-time").sum()

#forMonth_2
late_sum_2 = (df_select["Month_2"] == "Late").sum()
missed_sum_2 = (df_select["Month_2"] == "Missed").sum()
ontime_sum_2= (df_select["Month_2"] == "On-time").sum()

#forMonth_3
late_sum_3 = (df_select["Month_3"] == "Late").sum()
missed_sum_3 = (df_select["Month_3"] == "Missed").sum()
ontime_sum_3= (df_select["Month_3"] == "On-time").sum()

#forMonth_4
late_sum_4 = (df_select["Month_4"] == "Late").sum()
missed_sum_4 = (df_select["Month_4"] == "Missed").sum()
ontime_sum_4= (df_select["Month_4"] == "On-time").sum()

#forMonth_5
late_sum_5 = (df_select["Month_5"] == "Late").sum()
missed_sum_5 = (df_select["Month_5"] == "Missed").sum()
ontime_sum_5= (df_select["Month_5"] == "On-time").sum()

#forMonth_6
late_sum_6 = (df_select["Month_6"] == "Late").sum()
missed_sum_6 = (df_select["Month_6"] == "Missed").sum()
ontime_sum_6= (df_select["Month_6"] == "On-time").sum()


data = {
    "Months": ["Month_1", "Month_2", "Month_3", "Month_4","Month_5","Month_6"],
    "Late": [late_sum_1,late_sum_2,late_sum_3,late_sum_4,late_sum_5,late_sum_6],
    "Missed": [missed_sum_1,missed_sum_2,missed_sum_3,missed_sum_4,missed_sum_5,missed_sum_6],
    "On-time": [ontime_sum_1,ontime_sum_2,ontime_sum_3,ontime_sum_4,ontime_sum_5,ontime_sum_6]
}

df_monthly = pd.DataFrame(data)
st.write("<h4 style='text-align:center;'>Montly Payment Trend Table<h4>",unsafe_allow_html=True)
st.write(df_monthly)

fig = px.bar(
    df_monthly,
    x="Months",
    y=["Late", "Missed", "On-time"],
    title="Monthly Payment Trend",    
)

st.plotly_chart(fig, use_container_width=True)


##############    ######################     ###########################
#Missed payments by location
miss_month_1 = df_select[df_select["Month_1"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")
miss_month_2 = df_select[df_select["Month_2"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")
miss_month_3 = df_select[df_select["Month_3"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")
miss_month_4 = df_select[df_select["Month_4"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")
miss_month_5 = df_select[df_select["Month_5"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")
miss_month_6 = df_select[df_select["Month_6"] == "Missed"].groupby("Location").size().reset_index(name="missed_count")

miss_month_1["Month"] = "Month_1"
miss_month_2["Month"] = "Month_2"
miss_month_3["Month"] = "Month_3"
miss_month_4["Month"] = "Month_4"
miss_month_5["Month"] = "Month_5"
miss_month_6["Month"] = "Month_6"
miss_monthly = pd.concat([
    miss_month_1,
    miss_month_2,
    miss_month_3,
    miss_month_4,
    miss_month_5,
    miss_month_6
])
# st.write(miss_month_1)
# st.write(miss_monthly)
fig = px.line(
    miss_monthly,
    x="Month",
    y="missed_count",
    color="Location",
    markers=True,
    title="Monthly Missed Payment Trend by Location"
)

st.plotly_chart(fig, use_container_width=True)

##############    ######################     ###########################
#Missed payments by employment
miss_month_1 = df_select[df_select["Month_1"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")
miss_month_2 = df_select[df_select["Month_2"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")
miss_month_3 = df_select[df_select["Month_3"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")
miss_month_4 = df_select[df_select["Month_4"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")
miss_month_5 = df_select[df_select["Month_5"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")
miss_month_6 = df_select[df_select["Month_6"] == "Missed"].groupby("Employment_Status").size().reset_index(name="missed_count")

miss_month_1["Month"] = "Month_1"
miss_month_2["Month"] = "Month_2"
miss_month_3["Month"] = "Month_3"
miss_month_4["Month"] = "Month_4"
miss_month_5["Month"] = "Month_5"
miss_month_6["Month"] = "Month_6"
miss_monthly = pd.concat([
    miss_month_1,
    miss_month_2,
    miss_month_3,
    miss_month_4,
    miss_month_5,
    miss_month_6
])
# st.write(miss_month_1)
# st.write(miss_monthly)
fig = px.area(
    miss_monthly,
    x="Month",
    y="missed_count",
    color="Employment_Status",
    markers=True,
    title="Monthly Missed Payment Trend by Employment_Status"
)

st.plotly_chart(fig, use_container_width=True)
##############    ######################     ###########################
#Payment behavior by customer
#အပေါ်က On-time,Missed,Late% ရှာတာနဲ့ အတူတူပဲထင်လို့  ချန်ခဲ့

##############    ######################     ###########################
#Low / Medium / High Risk customers
months = [
    "Month_1", "Month_2", "Month_3",
    "Month_4", "Month_5", "Month_6"
]

score_map = {
    "On-time": 0,
    "Late": 1,
    "Missed": 2
}

df_select["Risk_Score"] = df_select[months].replace(score_map).sum(axis=1)
def risk_level(score):
    if score <= 2:
        return "Low Risk"
    elif score <= 5:
        return "Medium Risk"
    else:
        return "High Risk"

df_select["Risk_Level"] = df_select["Risk_Score"].apply(risk_level)
selection_columns=df_select[["Customer_ID","Location","Month_1","Month_2","Month_3","Month_4","Month_5","Month_6","Risk_Level"]]
st.write("<h4 style='text-align:center;'>Low/Medium/High Risk Customers Table<h4>",unsafe_allow_html=True)
st.dataframe(
    selection_columns,
    use_container_width=True,
    height=250
)
df_risk_level=df_select["Risk_Level"].value_counts().reset_index()
st.write("<h4 style='text-align:center; padding:0; margin: 10px 0px;'>Low/Medium/High Risk Count Table<h4>",unsafe_allow_html=True)
st.write(df_risk_level)

fig=px.bar(
    df_risk_level,
    x="Risk_Level",
    y="count",
    color="Risk_Level",
    title="Low / Medium / High Risk customers "
)
st.plotly_chart(fig,use_container_width=True)

##############    ######################     ###########################
#Delinquency rate
#အပေါ်မှာ ပါပြီး
##############    ######################     ###########################
#High-risk customers by location
df_H_risk_by_Location=df_select[df_select["Risk_Level"]=="High Risk"].groupby("Location").size().reset_index(name="High Risk Count")

st.write("<h4 style='text-align:center;'>High Risk Customers By Location Table<h4>",unsafe_allow_html=True)
st.write(df_H_risk_by_Location)

# fig=px.bar(
#     df_H_risk_by_Location,
#     x="Location",
#     y="High Risk Count",    
#     color="Location",
#     title="High Risk Customers By Location "
# )
# st.plotly_chart(fig,use_container_width=True)

fig = go.Figure()

# တုတ် (stick)
for i, row in df_H_risk_by_Location.iterrows():
    fig.add_shape(
        type="line",
        x0=row["Location"],
        y0=0,
        x1=row["Location"],
        y1=row["High Risk Count"],
        line=dict(color="gray", width=3)
    )

# လုံး (lollipop head)
fig.add_trace(
    go.Scatter(
        x=df_H_risk_by_Location["Location"],
        y=df_H_risk_by_Location["High Risk Count"],
        mode="markers",
        marker=dict(size=18, color=["green", "orange", "red"]),
        showlegend=False
    )
)

fig.update_layout(
    title="High Risk Customers By Location",
    xaxis_title="Location",
    yaxis_title="High Risk Count",
    template="plotly_white"
)

st.plotly_chart(fig, use_container_width=True)
##############    ######################     ###########################
#Risk by employment
df_risk_by_emp=df_select.groupby(["Employment_Status","Risk_Level"])["Risk_Level"].size().reset_index(name="Risk Count")

st.write("<h4 style='text-align:center;'> Risk Level By Employment Status Table<h4>",unsafe_allow_html=True)
# st.write(df_risk_by_emp)
st.dataframe(
    df_risk_by_emp,
    use_container_width=True,
    height=250
)
fig = px.treemap(
    df_risk_by_emp,
    path=["Employment_Status","Risk_Level"],
    values="Risk Count",
    color="Risk_Level",
    title="Employment by Risk Level"
)
st.plotly_chart(fig, use_container_width=True)
##############    ######################     ###########################
#Risk by card type
df_risk_by_card=df_select.groupby(["Credit_Card_Type","Risk_Level"])["Risk_Level"].size().reset_index(name="Risk Count")

st.write("<h4 style='text-align:center;'> Risk Level By Credit Card Type Table<h4>",unsafe_allow_html=True)
st.write(df_risk_by_card)
fig = px.bar(
    df_risk_by_card,
    x="Credit_Card_Type",
    y="Risk Count",
    color="Risk_Level",
    barmode="group",
    title="Risk Level by Credit Card Type"
)

st.plotly_chart(fig, use_container_width=True)
##############    ######################     ###########################
#Top high-risk customers
df_top_H_risk_Customers=df_select[df_select["Risk_Level"]=="High Risk"].head(10)
top_10_selected=df_top_H_risk_Customers[["Customer_ID", "Location", "Risk_Score", "Risk_Level"]]

st.write("<h4 style='text-align:center;'>Top 10 High Risk Customers Table<h4>",unsafe_allow_html=True)
st.write(top_10_selected)

st.write("<h4 style='text-align:center;'>Top 10 High Risk Customers By Location Table<h4>",unsafe_allow_html=True)
df_top_by_loc=top_10_selected.groupby("Location").size().reset_index(name="count")
st.write(df_top_by_loc)
fig = px.bar(
    df_top_by_loc,
    x="Location",
    y="count",
    color="Location",    
    title="Top 10 High Risk Customers By Location"
)

st.plotly_chart(fig, use_container_width=True)
