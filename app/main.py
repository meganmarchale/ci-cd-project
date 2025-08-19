import streamlit as st
import os

# The environment will be passed in as ENV_NAME (dev, qa, prod)
env = os.getenv("ENV_NAME", "dev").lower()

if env == "dev":
    st.set_page_config(page_title="Dev Environment")
    st.markdown("<body style='background-color: lightgreen;'>", unsafe_allow_html=True)
    st.title("🚀 Dev Environment")
    st.write("This is the development version of the app.")

elif env == "qa":
    st.set_page_config(page_title="QA Environment")
    st.markdown("<body style='background-color: khaki;'>", unsafe_allow_html=True)
    st.title("🧪 QA Environment")
    st.write("This is the QA version of the app.")

else:  # prod
    st.set_page_config(page_title="Production Environment")
    st.markdown("<body style='background-color: lightcoral;'>", unsafe_allow_html=True)
    st.title("🏭 Production Environment")
    st.write("This is the production version of the app.")
