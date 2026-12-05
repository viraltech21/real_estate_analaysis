import streamlit as st
import pandas as pd
import numpy as np

import pickle
st.set_page_config(page_title="Viz Demo")
#property_type	sector	bedRoom	bathroom	balcony	agePossession	built_up_area	servant room	store room	furnishing_type	luxury_category	floor_category
with open('df.pkl','rb') as file:
    df=pickle.load(file)

with open('pipeline.pkl','rb') as file:
    pipeline=pickle.load(file)


st.header('Enter your inputs')
#property_type
property_type= st.selectbox('Property Type',['flat','house'])

#sector
sector=st.selectbox('Sector',sorted(df['sector'].unique().tolist()))

bedRooms=float(st.selectbox('Number of Bedroom',sorted(df['bedRoom'].unique().tolist()))
)
bathRooms=float(st.selectbox('Number of bathrooms',sorted(df['bathroom'].unique().tolist())))

balcony=st.selectbox('Number of Balcony',sorted(df['balcony'].unique().tolist()))

property_age=st.selectbox('Property Age',sorted(df['agePossession'].unique().tolist()))

built_up_area=float(st.number_input('Built Up area'))

servant_room=float(st.selectbox('Servant Room',sorted(df['servant room'].unique().tolist())))

store_room=float(st.selectbox('Store Room',sorted(df['store room'].unique().tolist())))

furnishing_type=st.selectbox('Furnishing Type',sorted(df['furnishing_type'].unique().tolist()))

luxury_category=st.selectbox('Luxury Category',sorted(df['luxury_category'].unique().tolist()))

floor_category=st.selectbox('Floor Category',sorted(df['floor_category'].unique().tolist()))

#furnishing_type	luxury_category	floor_category

if st.button("Predict"):

    data = [[
        property_type, sector, bedRooms, bathRooms, balcony,
        property_age, built_up_area, servant_room, store_room,
        furnishing_type, luxury_category, floor_category
    ]]

    columns = [
        'property_type', 'sector', 'bedRoom', 'bathroom', 'balcony',
        'agePossession', 'built_up_area', 'servant room', 'store room',
        'furnishing_type', 'luxury_category', 'floor_category'
    ]

    one_df = pd.DataFrame(data, columns=columns)

    


    base_price=np.expm1(pipeline.predict(one_df))[0]
    low=base_price -0.22
    high=base_price + 0.22

    st.text("The price of the flat is between {} Cr and {} Cr".format(round(low,2),round(high,2)))