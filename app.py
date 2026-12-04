
import streamlit as st
import pandas as pd
import plotly.express as px

#set up dashboard
st.set_page_config(page_title="Movie Dashboard", layout="wide")
st.title("Movie Analytics Dashboard")
st.write("Movie trends, ratings, and audience engagement.")

#load CSV files created using PySpark
releases = pd.read_csv("releases.csv")
genres = pd.read_csv("genres.csv")
engagement = pd.read_csv("engagement.csv")
yearly_ratings = pd.read_csv("yearly_ratings.csv")

#chart 1: Number of movies released each year
fig1 = px.line(releases,x="release_year",y="movie_count",title="Movie Releases by Year")

#chart 2: Average movie rating by genre
#rating calculations include only movies with 100+ votes
fig2 = px.bar( genres,x="genre",y="average_rating",title="Average Rating by Genre")

#chart 3: Number of movies in each voting category
fig3 = px.bar(engagement,x="vote_category",y="movie_count",title="Audience Engagement")

#chart 4: Average rating by release year
#only includes movies with at least 100 votes
fig4 = px.line(yearly_ratings,x="release_year",y="average_rating",title="Average Rating by Year",markers=True)
fig4.update_xaxes(dtick=1)

#display four charts 
col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(fig1, use_container_width=True)
    st.plotly_chart(fig3, use_container_width=True)

with col2:
    st.plotly_chart(fig2, use_container_width=True)
    st.plotly_chart(fig4, use_container_width=True)
