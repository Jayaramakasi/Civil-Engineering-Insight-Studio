import streamlit as st

st.title("Civil Engineering Insight Studio")
st.write("Welcome! Your setup is working 🎉")
from dotenv import load_dotenv
import streamlit as st
import os
import google.generativeai as genai
from PIL import Image

load_dotenv()

genai.configure(api_key=os.getenv("AIzaSyB11h26uJRdP0vcttoLFsYK"))

model = genai.GenerativeModel("gemini-pro-vision")

# Function to get Gemini response
def get_gemini_response(input_text, image, prompt):
    model = genai.GenerativeModel("gemini-pro-vision")
    response = model.generate_content([input_text, image[0], prompt])
    return response.text

def input_image_setup(uploaded_file):
    if uploaded_file is not None:
        bytes_data = uploaded_file.getvalue()
        image_parts = [
            {
                "mime_type": uploaded_file.type,
                "data": bytes_data
            }
        ]
        return image_parts
    else:
        raise FileNotFoundError("No file uploaded")

input_prompt = """
You are a civil engineer. Analyze the given image of a civil engineering structure and provide the following details:

1. Type of structure
2. Materials used
3. Structural components
4. Construction method
5. Notable features
6. Estimated construction stage

Provide a clear and detailed explanation for each item.
"""
#Initialize Streamlit app
st.set_page_config(
    page_title="Civil Engineering Insight Studio",
    page_icon="🏗️"
)
st.header("🏗️ Civil Engineering Insight Studio")
input_text = st.text_input("📝 Input Prompt:", key="input")
uploaded_file = st.file_uploader( "📂 Choose an image...",type=["jpg", "jpeg", "png"])

if uploaded_file is not None:
    image = Image.open(uploaded_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

submit = st.button("🚀 Describe Structure")

# If submit button is clicked
if submit:
    try:
        image_data = input_image_setup(uploaded_file)
        response = get_gemini_response(input_text, image_data, input_prompt)
        st.subheader("📌 Description of the Civil Engineering Structure:")
        st.markdown(f"<div class='st-tab'>{response}</div>", unsafe_allow_html=True)

    except Exception as e:
        st.error(f"⚠️ Error: {str(e)}")



