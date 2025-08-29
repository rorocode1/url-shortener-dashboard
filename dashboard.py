import streamlit as st
import requests

st.title("🌐 URL Shortener Dashboard")

# Input for new URL
url_input = st.text_input("Enter a URL to shorten:")

if st.button("Shorten"):
    if url_input:
        try:
            # Send request to Flask backend
            response = requests.post("http://127.0.0.1:5000/shorten", json={"url": url_input})
            data = response.json()
            short_url = data.get("short_url", "Error shortening URL")

            st.success(f"Shortened URL: {short_url}")

            # Store in session state
            if "urls" not in st.session_state:
                st.session_state.urls = []
            st.session_state.urls.append({"original": url_input, "short": short_url})

        except Exception as e:
            st.error(f"Error: {e}")

# Display previously shortened URLs
if "urls" in st.session_state and st.session_state.urls:
    st.subheader("Previously Shortened URLs")
    for item in st.session_state.urls:
        st.write(f"{item['original']} → {item['short']}")
