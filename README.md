# 🏡 StageCraft AI

**Virtual Staging for Top Agents**

StageCraft AI is a professional real estate virtual staging tool that uses AI (DALL-E 3) to transform empty room photos into beautifully furnished spaces. Perfect for real estate agents looking to showcase properties with stunning virtual staging.

---

## ✨ Features

- **AI-Powered Staging**: Leverages OpenAI's DALL-E 3 for photorealistic virtual staging
- **Multiple Design Styles**: Choose from 5 professional interior design styles
  - Modern Farmhouse
  - Mid-Century Modern
  - Scandinavian Minimalist
  - Industrial Loft
  - Luxury Contemporary
- **Room Type Selection**: Optimized prompts for different room types
  - Living Room
  - Bedroom
  - Dining Room
  - Home Office
- **Pro Mode**: Enhanced quality settings for professional results
- **High-Resolution Output**: Generate and download HD images
- **Professional UI**: Clean, real estate-focused interface
- **Before/After Comparison**: Side-by-side view of original and staged images

---

## 🚀 Quick Start

### Prerequisites

- Python 3.11 or higher
- OpenAI API key (with DALL-E 3 access)

### Installation

1. **Clone or download the project**:
   ```bash
   cd stagecraft-ai
   ```

2. **Create a virtual environment**:
   ```bash
   python3.11 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application

1. **Start the Streamlit app**:
   ```bash
   streamlit run app.py
   ```

2. **Open your browser** to the URL shown (typically `http://localhost:8501`)

3. **Enter your OpenAI API key** in the sidebar

4. **Upload an empty room photo** and click "Stage This Room"

---

## 📖 Usage Guide

### Step 1: Configure Settings

1. Enter your OpenAI API key in the sidebar (required)
2. Toggle "Pro Mode" for enhanced HD quality (optional)
3. Select your desired design style
4. Choose the room type

### Step 2: Upload Image

1. Click "Browse files" or drag-and-drop an image
2. Supported formats: JPG, JPEG, PNG
3. The original image will display in the left column

### Step 3: Generate Staged Image

1. Click the "🎯 Stage This Room" button
2. Wait 10-30 seconds for AI processing
3. View the virtually staged result in the right column

### Step 4: Download Result

1. Click "📥 Download High-Res Image" to save the staged photo
2. The filename includes the room type and style for easy organization

---

## 🎨 Design Styles Explained

- **Modern Farmhouse**: Rustic charm with contemporary comfort, featuring neutral tones and natural materials
- **Mid-Century Modern**: Clean lines, organic curves, and a mix of traditional and non-traditional materials
- **Scandinavian Minimalist**: Simple, functional design with light colors and natural elements
- **Industrial Loft**: Raw, unfinished aesthetic with exposed brick, metal, and wood
- **Luxury Contemporary**: Sophisticated elegance with high-end finishes and modern amenities

---

## 🔧 Technical Details

### Tech Stack

- **Frontend**: Streamlit (Python web framework)
- **AI Engine**: OpenAI DALL-E 3
- **Image Processing**: Pillow (PIL)
- **HTTP Requests**: requests library

### Architecture

The application follows a simple single-page architecture:

1. **UI Layer**: Streamlit components for user interaction
2. **Business Logic**: Image generation function with OpenAI API integration
3. **State Management**: Streamlit session state for generated images
4. **Error Handling**: Comprehensive try-catch blocks with user-friendly messages

### API Usage

- **Model**: DALL-E 3
- **Image Size**: 1024x1024 pixels
- **Quality Options**: Standard or HD (Pro Mode)
- **Cost**: Varies based on OpenAI pricing (check OpenAI's pricing page)

---

## ⚠️ Error Handling

The application includes robust error handling for:

- **Missing API Key**: Warning message prompts user to enter key
- **Invalid API Key**: Error message with troubleshooting guidance
- **Network Issues**: Timeout and connection error handling
- **API Rate Limits**: Clear error messages for quota exceeded
- **Invalid Image Format**: File type validation on upload

---

## 🔒 Security Notes

- API keys are masked in the UI (password field)
- API keys are not stored or logged
- All processing happens in real-time (no server-side storage)
- Images are not saved on the server

---

## 📝 Best Practices

### For Best Results:

1. **Use well-lit photos** with clear room architecture
2. **Capture the full room** to show scale and layout
3. **Avoid cluttered spaces** - the AI works best with empty rooms
4. **Use high-resolution source images** for better output quality
5. **Enable Pro Mode** for client-facing presentations

### Tips for Real Estate Agents:

- Generate multiple styles to show clients different options
- Use consistent lighting in source photos for uniform results
- Download and organize staged images by property address
- Consider the target market when selecting design styles

---

## 🐛 Troubleshooting

### Common Issues:

**Issue**: "Please enter your API Key to start staging"
- **Solution**: Enter a valid OpenAI API key in the sidebar

**Issue**: Generation takes too long or times out
- **Solution**: Check your internet connection and try again

**Issue**: Error message about API quota
- **Solution**: Check your OpenAI account for available credits

**Issue**: Generated image doesn't match the room
- **Solution**: DALL-E 3 generates new images based on prompts, not edits. Try different styles or room types.

---

## 📄 License

This project is provided as-is for educational and commercial use.

---

## 🤝 Support

For issues, questions, or feature requests, please contact your development team.

---

## 🎯 Future Enhancements

Potential features for future versions:

- Image-to-image editing (preserve original room structure)
- Batch processing for multiple rooms
- Custom style creation
- Cost estimation before generation
- Image history and gallery
- Export to PDF reports
- Integration with MLS platforms

---

**Built with ❤️ for Real Estate Professionals**
