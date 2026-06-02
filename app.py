import streamlit as st
import easyocr
from PIL import Image
import numpy as np

# Title
st.title("Smart Vision AI")
st.write("This app is working!")

# Upload Image
uploaded_file = st.file_uploader(
    "Upload an Image",
    type=["jpg", "jpeg", "png"]
)

if uploaded_file is not None:
    # Display Image
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_container_width=True)

    # Convert Image
    img_array = np.array(image)

    # OCR Reader
    reader = easyocr.Reader(['en'])

    # Read Text
    result = reader.readtext(img_array)

    st.subheader("Recognized Text")

    if result:
        for detection in result:
            text = detection[1]
            confidence = detection[2]

            st.write(f"Text: {text}")
            st.write(f"Confidence: {confidence:.2f}")
            st.write("---")
    else:
        st.warning("No text detected.")