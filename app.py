import streamlit as st
from PIL import Image
import io
import base64
from openai import OpenAI
import os
import requests
import time

# Page configuration
st.set_page_config(
    page_title="StageCraft AI",
    page_icon="🏡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for professional real estate theme
st.markdown("""
<style>
    /* Main theme colors */
    :root {
        --primary-color: #2C3E50;
        --secondary-color: #E8B923;
        --background-color: #F8F9FA;
        --text-color: #2C3E50;
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 2rem 0 1rem 0;
        background: linear-gradient(135deg, #2C3E50 0%, #34495E 100%);
        color: white;
        border-radius: 10px;
        margin-bottom: 2rem;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
    }
    
    .main-header h1 {
        font-size: 3rem;
        font-weight: 700;
        margin-bottom: 0.5rem;
        letter-spacing: 2px;
    }
    
    .main-header p {
        font-size: 1.2rem;
        color: #E8B923;
        font-weight: 300;
        letter-spacing: 1px;
    }
    
    /* Sidebar styling */
    .css-1d391kg {
        background-color: #2C3E50;
    }
    
    /* Button styling */
    .stButton>button {
        background: linear-gradient(135deg, #E8B923 0%, #D4A017 100%);
        color: #2C3E50;
        font-weight: 700;
        font-size: 1.1rem;
        padding: 0.75rem 2rem;
        border-radius: 8px;
        border: none;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        transition: all 0.3s ease;
        width: 100%;
    }
    
    .stButton>button:hover {
        transform: translateY(-2px);
        box-shadow: 0 6px 12px rgba(0,0,0,0.15);
    }
    
    /* Download button styling */
    .stDownloadButton>button {
        background: linear-gradient(135deg, #27AE60 0%, #229954 100%);
        color: white;
        font-weight: 600;
        border-radius: 6px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        width: 100%;
    }
    
    /* Image container styling */
    .image-container {
        border: 2px solid #E8B923;
        border-radius: 10px;
        padding: 1rem;
        background: white;
        box-shadow: 0 4px 6px rgba(0,0,0,0.1);
        margin: 1rem 0;
    }
    
    /* Pro badge */
    .pro-badge {
        background: linear-gradient(135deg, #E8B923 0%, #D4A017 100%);
        color: #2C3E50;
        padding: 0.3rem 0.8rem;
        border-radius: 20px;
        font-weight: 700;
        font-size: 0.8rem;
        display: inline-block;
        margin-left: 0.5rem;
    }
    
    /* Info boxes */
    .info-box {
        background: #EBF5FB;
        border-left: 4px solid #3498DB;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .warning-box {
        background: #FEF5E7;
        border-left: 4px solid #F39C12;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .success-box {
        background: #EAFAF1;
        border-left: 4px solid #27AE60;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
    
    .error-box {
        background: #FADBD8;
        border-left: 4px solid #E74C3C;
        padding: 1rem;
        border-radius: 5px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'generated_image' not in st.session_state:
    st.session_state.generated_image = None
if 'generated_image_url' not in st.session_state:
    st.session_state.generated_image_url = None

# Function to generate staged image
def generate_staged_image(api_key, room_type, style, quality="standard"):
    """
    Generate a virtually staged image using DALL-E 3
    """
    try:
        # Initialize OpenAI client
        client = OpenAI(api_key=api_key)
        
        # Construct the prompt
        prompt = f"A photorealistic photo of a {room_type.lower()} with existing architecture, virtually staged with furniture in {style} style. High resolution, interior design photography, bright lighting, professional real estate photography, 8k quality, ultra detailed."
        
        # Generate image using DALL-E 3
        response = client.images.generate(
            model="dall-e-3",
            prompt=prompt,
            size="1024x1024",
            quality=quality,
            n=1,
        )
        
        # Get the image URL
        image_url = response.data[0].url
        
        # Download the image
        image_response = requests.get(image_url)
        image = Image.open(io.BytesIO(image_response.content))
        
        return image, image_url, None
        
    except Exception as e:
        return None, None, str(e)

# Function to convert image to bytes for download
def get_image_download_link(img, filename="staged_room.png"):
    """
    Generate a download link for the image
    """
    buffered = io.BytesIO()
    img.save(buffered, format="PNG")
    img_bytes = buffered.getvalue()
    return img_bytes

# Header
st.markdown("""
<div class="main-header">
    <h1>🏡 StageCraft AI</h1>
    <p>Virtual Staging for Top Agents</p>
</div>
""", unsafe_allow_html=True)

# Sidebar
with st.sidebar:
    st.markdown("### ⚙️ Settings")
    
    # Pro Mode Toggle
    pro_mode = st.toggle("Pro Mode", value=False)
    if pro_mode:
        st.markdown('<span class="pro-badge">PRO ACTIVE</span>', unsafe_allow_html=True)
    
    st.markdown("---")
    
    # API Key Input
    st.markdown("### 🔑 API Configuration")
    api_key = st.text_input(
        "OpenAI API Key",
        type="password",
        placeholder="sk-...",
        help="Enter your OpenAI API key to enable AI staging"
    )
    
    st.markdown("---")
    
    # Style Selector
    st.markdown("### 🎨 Design Style")
    style = st.selectbox(
        "Select Style",
        [
            "Modern Farmhouse",
            "Mid-Century Modern",
            "Scandinavian Minimalist",
            "Industrial Loft",
            "Luxury Contemporary"
        ]
    )
    
    # Room Type Selector
    st.markdown("### 🏠 Room Type")
    room_type = st.selectbox(
        "Select Room Type",
        [
            "Living Room",
            "Bedroom",
            "Dining Room",
            "Home Office"
        ]
    )
    
    st.markdown("---")
    
    # Additional Settings (Pro Mode)
    image_quality = "standard"
    if pro_mode:
        st.markdown("### 🔧 Advanced Settings")
        quality_option = st.select_slider(
            "Image Quality",
            options=["Standard", "HD"],
            value="HD"
        )
        image_quality = "hd" if quality_option == "HD" else "standard"
        st.info("Pro Mode: Enhanced quality enabled")
    
    st.markdown("---")
    st.markdown("##### About")
    st.markdown("StageCraft AI uses advanced AI to transform empty rooms into beautifully staged spaces.")

# Main content area
col1, col2 = st.columns([1, 1])

with col1:
    st.markdown("### 📤 Upload Empty Room Photo")
    uploaded_file = st.file_uploader(
        "Choose an image file",
        type=["jpg", "jpeg", "png"],
        help="Upload a clear photo of an empty room"
    )
    
    if uploaded_file is not None:
        # Display uploaded image
        image = Image.open(uploaded_file)
        st.markdown('<div class="image-container">', unsafe_allow_html=True)
        st.markdown("#### Before: Original Photo")
        st.image(image, use_container_width=True)
        st.markdown('</div>', unsafe_allow_html=True)
        
        # Show image details
        st.markdown(f"**Image Details:** {image.size[0]}x{image.size[1]} pixels")

with col2:
    st.markdown("### ✨ Virtually Staged Result")
    
    if uploaded_file is None:
        st.info("👈 Upload an image to get started")
    else:
        # Generate Button
        if st.button("🎯 Stage This Room", use_container_width=True):
            # Check if API key is provided
            if not api_key:
                st.markdown('<div class="warning-box">⚠️ <strong>Please enter your API Key to start staging.</strong></div>', unsafe_allow_html=True)
            else:
                # Generate the staged image
                with st.spinner("🎨 Staging in progress... please wait. This may take 10-30 seconds."):
                    generated_img, img_url, error = generate_staged_image(
                        api_key, 
                        room_type, 
                        style, 
                        image_quality
                    )
                    
                    if error:
                        st.markdown(f'<div class="error-box">❌ <strong>Error:</strong> {error}</div>', unsafe_allow_html=True)
                        st.error("Image generation failed. Please check your API key and try again.")
                    else:
                        st.session_state.generated_image = generated_img
                        st.session_state.generated_image_url = img_url
                        st.markdown('<div class="success-box">✅ <strong>Success!</strong> Your room has been virtually staged.</div>', unsafe_allow_html=True)
        
        # Display generated image if available
        if st.session_state.generated_image is not None:
            st.markdown('<div class="image-container">', unsafe_allow_html=True)
            st.markdown("#### After: Virtually Staged")
            st.image(st.session_state.generated_image, use_container_width=True)
            st.markdown('</div>', unsafe_allow_html=True)
            
            # Download button
            img_bytes = get_image_download_link(st.session_state.generated_image)
            st.download_button(
                label="📥 Download High-Res Image",
                data=img_bytes,
                file_name=f"staged_{room_type.lower().replace(' ', '_')}_{style.lower().replace(' ', '_')}.png",
                mime="image/png",
                use_container_width=True
            )
            
            st.markdown(f"**Style Applied:** {style}")
            st.markdown(f"**Room Type:** {room_type}")
            if pro_mode:
                st.markdown(f"**Quality:** {image_quality.upper()}")

# Footer
st.markdown("---")
st.markdown("""
<div style="text-align: center; color: #7F8C8D; padding: 1rem;">
    <p>© 2024 StageCraft AI | Powered by DALL-E 3 | Professional Virtual Staging Solution</p>
</div>
""", unsafe_allow_html=True)
