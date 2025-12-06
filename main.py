import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.title("Stat Tracker for NBA")

df1 = pd.read_csv("Player Per Game.csv")
df2 = pd.read_csv("Team Stats Per Game.csv")
df3 = pd.read_csv("Opponent Stats Per Game.csv")

df1_columns = df1.columns.to_list()
df2_columns = df2.columns.to_list()
df3_columns = df3.columns.to_list()

players = df1['player'].to_list()
player_selection = st.selectbox("Enter player name:", players)
player_data = df1[df1['player'] == player_selection]
selected_columns = st.multiselect("Choose filters", df1_columns, default = df1_columns)
filtered_df1 = player_data[selected_columns]

st.subheader(f"Stats for {player_selection}")
st.dataframe(filtered_df1)

teams = df2['team'].to_list()
team_selection = st.selectbox("Enter team name", teams)
team_data = df2[df2['team'] == team_selection]
selected_columns2 = st.multiselect("Choose filters", df2_columns, default = df2_columns)
filtered_df2 = team_data[selected_columns2]

st.subheader(f"Stats for {team_selection}")
st.dataframe(team_data)

teams2 = df3['team'].to_list()
team_selection2 = st.selectbox("Opponent stats against selected team", teams2)
team_data2 = df3[df3['team'] == team_selection2]
selected_columns3 = st.multiselect("Choose filters", df3_columns, default = df3_columns)
filtered_df3 = team_data[selected_columns2]

st.subheader(f"Opponent stats against {team_selection2}")
st.dataframe(team_data2)