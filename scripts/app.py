import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
from PIL import Image
from utils.caption_generator import generate_caption

st.set_page_config(page_title="AI Image Analyzer", page_icon="🤖", layout="wide")

st.title("🤖 AI Image Caption Generator")
st.markdown("Upload an image and let AI generate captions, tags and category.")

uploaded_file = st.file_uploader("📤 Upload an image", type=["jpg","jpeg","png"])

if uploaded_file:

    image = Image.open(uploaded_file)

    col1, col2 = st.columns(2)

    with col1:
        st.image(image, caption="Uploaded Image", use_container_width=True)

    with col2:

        if st.button("🔍 Analyze Image"):

            result = generate_caption(image)

            st.subheader("📝 Caption")
            st.success(result["caption"])

            st.subheader("🏷 Tags")
            st.info(result["tags"])

            st.subheader("📂 Category")
            st.warning(result["category"])