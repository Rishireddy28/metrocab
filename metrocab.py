import streamlit as st
st.title("METRO + CAB BOOKING")
#Metro Stations list
stations=[
    "SELECT",
    "JNTUH",
    "MYP",
    "Ammerpet",
    "LB NAGAR"
]
from_station=st.selectbox("from Station",stations)
to_station=st.selectbox("To Station",stations)
tickets=st.number_input("Number of Tickets",min_value=1,value=1)
need_cab=st.radio("Do you need a cab?",
                  ["Yes","No"],index=None)
cab_destination=""
cab_fare=0
if need_cab=="Yes":
    cab_destination=st.text_input("Destination")
    cab_fare=130
if st.button("BOOK"):
    if from_station==to_station:
        st.error("Both stations are same!")
    else:
        metro_fare=30 * tickets
        total=metro_fare+cab_fare
        st.success("Booking Done!")
        st.subheader("***Bill Details***")
        st.write(f"from_station: {from_station}")
        st.write(f"to_station:{to_station}")
        st.write(f"tickets {tickets}")
        st.write(f"metrobill:{metro_fare}")
        if need_cab=="Yes":
            st.write(f"Cab From:{to_station}")
            st.write(f"to: {cab_destination}")
            st.write(f"cab bill:{cab_fare}")
            st.write(f"Total:{total}")