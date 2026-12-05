import streamlit as st
import pandas as pd
import folium
from streamlit_folium import st_folium
from module.itenerary import plan
def display_map(destination):
    data=pd.read_csv("data/attractions.csv")
    data=data[data["destination"].str.lower()==destination.lower()].copy()
    
    data["latitude"]=pd.to_numeric(data["latitude"], errors="coerce")
    data["longitude"]=pd.to_numeric(data["longitude"], errors="coerce")
    data=data.dropna(subset=["latitude", "longitude"])
    center=[data["latitude"].mean(), data["longitude"].mean()]
    create_map=folium.Map(location=center, zoom_start=100)
    for _, value in data.iterrows():
        folium.Marker(location=[value["latitude"], value["longitude"]], popup=value["place_name"], tooltip=value["place_name"]).add_to(create_map)
    st_folium(create_map, width=900, height=400)



st.set_page_config(page_title="WANDERAI", page_icon="🌍", layout="wide")
st.title("welcome to the trip planner")
st.subheader("select your personal preferences ")
st.divider()
col1, col2=st.columns(2)
with col1:
    destination=st.selectbox("select your destination", ["Ooty", "Kodaikanal", "Coimbatore"])
    budget=st.number_input("select your budget: ",min_value=500, max_value=10000, value=500, step=100)
with  col2:
    days=st.number_input("enter number of days: ", min_value=1, max_value=10, value=2)
    preference=st.multiselect("choose your preferences :", ["adventure", "sightseeing", "nature", "culture","religious", "wellness", "shopping" ])
    travel=st.selectbox("mode of transport: ", ["bus", "car", "train"])
st.divider()

if st.button("Plan My Trip", use_container_width=True):

    if not preference:
        st.warning("Please select at least one interest.")

    else:
        result = plan(
            destination,
            preference,
            budget,
            days
        )

        if result is not None:
            st.session_state["itinerary"] = result
            st.session_state["trip_destination"] = destination


if "itinerary" in st.session_state:

    st.subheader(" Your Travel Itinerary")

    itinerary = st.session_state["itinerary"]
    left, right=st.columns([1,1.3])
    with left:

        for day, attractions in itinerary.items():

            with st.expander(f" Day {day}", expanded=True):

                for place in attractions:
                    st.markdown(
                        f"### {place['place_name']}"
                    )

                    st.write(
                        "Entry Cost: ₹",
                        place["entry_cost_inr"]
                    )

                    st.write(
                        " Type:",
                        place["indoor_outdoor"]
                    )

            st.divider()
    with right:

        st.subheader(" Explore Attractions on Map")

        display_map(
            st.session_state["trip_destination"]
        )


            
