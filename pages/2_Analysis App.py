import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
from wordcloud import WordCloud
import matplotlib.pyplot as plt
import pickle
import seaborn as sns

st.set_page_config(page_title="Plotting data")
st.title('Analytics')
new_df=pd.read_csv('C:/Users/harsh/Downloads/real-estate-app/datasets/data_viz1.csv')

with open('C:/Users/harsh/Downloads/real-estate-app/datasets/feature_text.pkl','rb') as file:
    feature_text=pickle.load(file)

group_df = new_df.groupby('sector')[
    ['price', 'price_per_sqft', 'built_up_area', 'latitude', 'longitiude']
].mean()
st.title('GeoMap')
fig = px.scatter_map(group_df, lat="latitude", lon="longitiude",     color="price_per_sqft", size="built_up_area",
                    color_continuous_scale=px.colors.cyclical.IceFire,width=1200,height=700,hover_name=group_df.index,
                    size_max=15, zoom=10)
st.plotly_chart(fig,use_container_width=True)
st.title('WordCloud')
wordcloud = WordCloud(width = 800, height = 800, 
                      background_color ='white', 
                      stopwords = set(['s']),  # Any stopwords you'd like to exclude
                      min_font_size = 10).generate(feature_text)

fig1, ax = plt.subplots(figsize=(8, 8))
plt.imshow(wordcloud, interpolation='bilinear') 
plt.axis("off") 
plt.tight_layout(pad = 0) 
st.pyplot(fig1)
st.title('Area Vs price')
property_type=st.selectbox('Select property type',['flat','house'])
if property_type=='house':
    fig2= px.scatter(new_df[new_df['property_type']=='house'], x="built_up_area", y="price", color="bedRoom", title="Area Vs Price")
    st.plotly_chart(fig2,use_container_width=True)

else:
    fig2= px.scatter(new_df[new_df['property_type']=='flat'], x="built_up_area", y="price", color="bedRoom", title="Area Vs Price")
    st.plotly_chart(fig2,use_container_width=True)


st.header('BhK Pie Chart')
sector_options = new_df['sector'].unique().tolist()
sector_options.insert(0, 'overall')
selected_sector=st.selectbox('Select sector',sector_options)
if selected_sector=='overall':
    fig3= px.pie(new_df, names='bedRoom', title='Total Bill Amount by Day')
    st.plotly_chart(fig3,use_container_width=True)
else:
    fig4= px.pie(new_df[new_df['sector']==selected_sector], names='bedRoom', title='Total Bill Amount by Day')
    st.plotly_chart(fig4,use_container_width=True)

st.header('bhk Vs price')
fig5= px.box(new_df[new_df['bedRoom'] <= 4], x='bedRoom', y='price', title='BHK Price Range')
st.plotly_chart(fig5,use_container_width=True)


st.header('House Vs flat')

fig, ax = plt.subplots(figsize=(10, 6))

sns.kdeplot(
    data=new_df,
    x="price",
    hue="property_type",
    fill=True,
    common_norm=False,
    alpha=0.4,
    ax=ax
)

ax.set_title("Price Distribution: House vs Flat")

st.pyplot(fig)





