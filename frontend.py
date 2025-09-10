import streamlit as st
import requests

API_URL = 'http://127.0.0.1:5000/'

st.title("User Management Dashboard")

if st.button("Load User"):
    response = requests.get(f"{API_URL}")
    if response.status_code == 200:
        users = response.json()
        for user in users:
            st.write(f"ID: {user['id']} | Name: {user['name']} | Age: {user['age']}")
    else:
        st.error("Failed to load users")
st.subheader("add new user")
name=st.text_input("Name")
age=st.number_input("Age",min_value=0,step=1)
if st.button("add User"):
    payload=requests.post(f"{API_URL}/users",json=payload)
    if response.status_code==201:
        st.success("user Adder Successfully")
    else:
        st.error("failed to add user")
st.subheader("Delete user by ID")
delete_id=st.number_input("User ID to delete")
if st.button("Delete user"):
    response=requests.delete(f"{API_URL}/users/{int(delete_id)}")
    if response.status_code==200:
        st.success(f"User{delete_id} deleted successfully")
    else:
        st.error("failed to delete user")