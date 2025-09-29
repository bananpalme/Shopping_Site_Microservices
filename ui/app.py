import streamlit as st
import requests

st.set_page_config(layout="centered")

if "page" not in st.session_state:
    st.session_state["page"] = "login" 

page = st.session_state["page"]

def login_page():

    st.title('Login')
    
    name = st.text_input('Name')
    password = st.text_input('Password', type="password")

    if st.button("Login"):
        response = requests.post(
            "http://localhost:5000/login",
        json={"username": name, "password": password}
        )
        if response.status_code == 200:
            st.success("Logged in successfully!")
            st.session_state["page"] = "dashboard"
            return
        else:
            st.error("Login failed!")

    '-------------'

    if st.button("Register account"):
        st.session_state["page"] = "register"

def register_page():
    st.title('Register')
    
    register_name = st.text_input("Register Name")
    register_password = st.text_input("Register Password", type="password")

    if st.button("Register"):
        response = requests.post(
            "http://localhost:5000/profile",
            json={"username": register_name, "password": register_password}
        )
        if response.status_code == 201:
            st.success("Registered successfully!")
            st.session_state["page"] = "login"
            return
        else:
            st.error("Registration failed!")

def dashboard_page():
    st.title("Dashboard")
    """
    hows it hanging brotha?
    """

    

    "-----"

    if st.button("Logout"):
        st.session_state["page"] = "login"
        return

if st.session_state["page"] == "login":
    login_page()
elif st.session_state["page"] == "register":
    register_page()
elif st.session_state["page"] == "dashboard":
    dashboard_page()