# love_palm_reader.py

import streamlit as st
import time

st.set_page_config(page_title="Palm Scanner", layout="centered")

st.title("🖐️ Palm Scanner")
st.markdown("### Show your palm to the camera and capture to scan your future...")

# CAMERA SECTION
image = st.camera_input("📸 Place your hand in front of the camera and click 'Take Photo'")

if image:
    with st.spinner("🔍 Scanning palm lines..."):
        time.sleep(1.5)
    st.success("✅ Scan Complete!")

    with st.spinner("🔎 Analyzing fate lines..."):
        time.sleep(2)

    st.markdown("### ✨ Prediction Ready ✨")
    st.markdown("""
    **Tum is college ki sabse pyaari aur khoobsurat ladki ho.**  
    Aur jo ladka tumhare saamne khada hai...  
    **Uska dil chahta hai tumhare saath ek chhoti si walk par jaana 💌**
    """)

    if st.button("💡 Aaj ka Bonus Tip"):
        st.markdown("""
        **Mera suggestion?**  
        **Jaana chahiye... ab toh fate ne bhi haan keh diya 😉💕**
        """)

st.markdown("---")
st.caption("Made for fun. Palm Scanner v1.0 🔮")
