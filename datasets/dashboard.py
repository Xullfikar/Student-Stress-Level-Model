import pandas as pd
import numpy as np
import seaborn as sns
import streamlit as st
import matplotlib.pyplot as plt
sns.set(style='dark')

def create_bystress_df(df):
    bystress_df = df.groupby(by="Stress_Level").Student_ID.nunique().reset_index()
    bystress_df.rename(columns={
        "Student_ID": "Student_Count"
    }, inplace=True)

    return bystress_df

def create_by_gpa_group_df(df):
    bygpa_group_df =  df.groupby(by="GPA_Group").Student_ID.nunique().reset_index()
    bygpa_group_df.rename(columns={
        "Student_ID": "Student_Count"
    }, inplace=True)

    return bygpa_group_df

def create_by_gpa_stress_df(df):
    bygpa_stress_df = df.groupby(by=["Stress_Level", "GPA_Group"]).Student_ID.nunique().reset_index()
    bygpa_stress_df.rename(columns={
        "Student_ID": "student_count"
    }, inplace=True)

    return bygpa_stress_df

def create_by_high_gpa_df(df):
    by_high_gpa_df = df[df["GPA_Group"] == "Diatas atau sama dengan 3.00"]

    return by_high_gpa_df   

df = pd.read_csv("./datasets/student_liestyle_clean_dataset.csv")

bystress_df = create_bystress_df(df)
bygpa_group_df = create_by_gpa_group_df(df)
bygpastress_df = create_by_gpa_stress_df(df)
by_highgpa_df = create_by_high_gpa_df(df)

st.header("Student Lifestyle Collection Dashboard :memo:")

with st.sidebar:
    st.markdown("<h1 style='text-align: center; color: white;'>Group 8:</h1>", unsafe_allow_html=True)
    st.image("./datasets/image/andi.jpg")
    st.markdown("<h2 style='text-align: center; color: white;'>2802538486 - Andi Zulfikar</h2>", unsafe_allow_html=True)

total_student = df.Student_ID.nunique()
st.metric("Total Student", value=total_student)

st.subheader("Student Demographics")
col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10,10))
    colors = ["#D15858", "#D3D3D3", "#D3D3D3"]
    sns.barplot(
        y="Student_Count",
        x="Stress_Level",
        data=bystress_df.sort_values(by="Student_Count", ascending=False),
        palette=colors,
        ax=ax
    )

    ax.set_title("Number of Customer by Stress Level", loc="center", fontsize=30)
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    ax.tick_params(axis='y', labelsize=20)
    ax.tick_params(axis='x', labelsize=25)
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10,10))
    colors = ["#D3D3D3", "#D15858"]
    plt.pie(
        x=bygpa_group_df["Student_Count"], 
        labels=bygpa_group_df["GPA_Group"],
        autopct='%1.1f%%',
        colors=colors,
        explode=(0.1, 0),
        textprops={'fontsize': 25}
    )
    ax.set_title("Number of Student by GPA Group", loc="center", fontsize=30)
    st.pyplot(fig)

st.subheader("Student Characteristic by GPA Group")
col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10,10))
    colors = ["#D3D3D3", "#D15858"]
    sns.histplot(
        data = df, 
        x="Sleep_Hours_Per_Day", 
        bins=20, 
        hue="GPA_Group",
        palette=colors,
        kde=True
    )
    ax.set_title("Number of Student by Sleep Hours and GPA Group")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

with col2:
    fig,ax = plt.subplots(figsize=(10,10))
    colors = ["#D3D3D3", "#D15858"]
    sns.histplot(
        data = df, 
        x="Study_Hours_Per_Day", 
        bins=20, 
        hue="GPA_Group",
        palette=colors,
        kde=True,
        ax=ax
    )

    ax.set_title("Distribusi Student by Study Hours and GPA Group")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

fig, ax = plt.subplots(figsize=(10,5))
colors = ["#D15858", "#D3D3D3"]
sns.barplot(
    y="student_count",
    x="Stress_Level",
    hue= "GPA_Group",
    data=bygpastress_df.sort_values(by="student_count", ascending=False),
    palette=colors,
    ax=ax
)
ax.set_title("Number of Student by Stress Level and GPA Group")
ax.set_ylabel(None)
ax.set_xlabel(None)
st.pyplot(fig)


st.subheader("The influence of variables on stress levels and GPA")

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.histplot(
        data = by_highgpa_df, 
        x="Study_Hours_Per_Day", 
        bins=20, 
        hue="Stress_Level",
        palette=["#D15858", "#F2CD5C", "#8FB2BF"],
        kde=True,
        ax=ax
    )
    ax.set_title("Number of Student high GPA by study hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.boxplot(
        data=df,
        x="Stress_Level",              
        y="Physical_Activity_Hours_Per_Day", 
        palette=["#F2CD5C", "#8FB2BF", "#D15858"],
        ax=ax     
    )
    ax.set_title("Number of Student by activity hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

col1, col2 = st.columns(2)

with col1:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.boxplot(
        data=df,
        x="Stress_Level",              
        y="Social_Hours_Per_Day", 
        palette=["#F2CD5C", "#8FB2BF", "#D15858"],     
    )
    ax.set_title("Number of Student by social hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.boxplot(
        data=df,
        x="Stress_Level",              
        y="Extracurricular_Hours_Per_Day", 
        palette=["#F2CD5C", "#8FB2BF", "#D15858"],     
    )
    ax.set_title("Number of Student by extracuriculer hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

st.subheader("The Effect of Non-educational activities on GPA")

col1, col2, col3 = st.columns(3)

with col1:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.regplot(
        data=df,
        x="Physical_Activity_Hours_Per_Day",
        y="GPA",                   
        scatter_kws={'alpha':0.6}, 
        line_kws={'color':'#D15858'},
        color="#8FB2BF"   
    )
    ax.set_title("Number of Student by physical activities hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

with col2:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.regplot(
        data=df,
        x="Social_Hours_Per_Day",
        y="GPA",                   
        line_kws={'color':'#D15858'},
        color="#8FB2BF"   
    )
    ax.set_title("Number of Student by social hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)

with col3:
    fig, ax = plt.subplots(figsize=(10,10))
    sns.regplot(
        data=df,
        x="Extracurricular_Hours_Per_Day",
        y="GPA",                   
        line_kws={'color':'#D15858'},
        color="#8FB2BF"   
    )
    ax.set_title("Number of Student by Extracurricular hours and Stress Level")
    ax.set_ylabel(None)
    ax.set_xlabel(None)
    st.pyplot(fig)