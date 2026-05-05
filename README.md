# GenAI Object Detection Project

## 📋 Overview

This project combines computer vision and artificial intelligence to detect and annotate objects in images captured from a webcam. It uses Google's **Gemini AI** model for intelligent object detection and the **Supervision** library for visualization of detection results.

## 🎯 Features

- **Real-time Webcam Capture**: Capture images directly from your webcam with keyboard controls
- **AI-Powered Object Detection**: Uses Google Gemini 3.5 Flash model for accurate object recognition
- **Automatic Annotation**: Draws bounding boxes and labels on detected objects
- **Visual Output**: Displays annotated images with customizable styling

## 🛠️ Project Structure

```
GenAI/
├── capture.py          # Webcam image capture module
├── main.py             # Object detection and annotation script
├── requirement.txt     # Project dependencies
└── README.md           # This file
```

### File Descriptions

**capture.py**
- Handles webcam initialization and image capture
- Captures frames from the default camera (index 0)
- Saves captured image as `sample.jpg`
- Keyboard controls: SPACE to capture, ESC to exit

**main.py**
- Loads the captured image
- Sends image to Google Gemini AI for object detection
- Processes detection results (bounding boxes and labels)
- Annotates the image with visual markers
- Displays the annotated result

## 📦 Requirements

The project requires the following Python packages:

- **google-genai**: Google's generative AI client library
- **Pillow**: Python imaging library for image handling
- **supervision**: Computer vision utilities for object detection annotation
- **opencv-python**: OpenCV library for camera/video operations

## 🚀 Installation

### Prerequisites

- Python 3.8 or higher
- A working webcam
- Google API key for Gemini access

### Setup Steps

1. **Clone or download the project**
   ```bash
   cd GenAI
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirement.txt
   ```

4. **Configure API Key** ⚠️
   - Update the API key in `main.py` with your Google Gemini API key
   - Replace `AIzaSyAnmGzjCi8tLtw5sUJCyzyKFY0lHOxTY9s` with your own key

## 📸 Usage

### Step 1: Capture an Image
```bash
python capture.py
```
- A camera window will open
- Press **SPACE** to capture an image
- Press **ESC** to exit without capturing
- The image will be saved as `sample.jpg`

### Step 2: Run Object Detection
```bash
python main.py
```
- The script will process `sample.jpg`
- Objects will be detected using Gemini AI
- An annotated image with bounding boxes and labels will be displayed
- The detection results are processed and visualized

### Combined Workflow
Run both scripts in sequence to capture and analyze in one session:
```bash
python capture.py && python main.py
```

## ⚙️ Configuration

### Model Settings (in main.py)

- **MODEL_NAME**: `gemini-3-flash-preview` - Fast and efficient model
- **Temperature**: `0.3` - Low temperature for consistent detections
- **INPUT_IMAGE**: `sample.jpg` - Default captured image
- **PROMPT**: Customizable detection prompt for different use cases

### Annotation Settings (in main.py)

- **BoxAnnotator thickness**: `8` - Bounding box line thickness
- **LabelAnnotator text_scale**: `1.5` - Label text size

## 🔑 API Key Management

⚠️ **Security Warning**: The API key is currently hardcoded in `main.py`. For production use:

```python
# Better approach using environment variables:
import os
API_KEY = os.getenv("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)
```

Set environment variable:
```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# Linux/Mac
export GEMINI_API_KEY=your_api_key_here
```

## 🎮 Keyboard Controls

| Key | Action |
|-----|--------|
| **SPACE** | Capture image from webcam |
| **ESC** | Exit without capturing |

## 📊 How It Works

1. **Image Capture**: OpenCV accesses the system camera and streams frames
2. **Detection**: Image is sent to Google Gemini AI with a detection prompt
3. **Parsing**: Response is parsed to extract bounding boxes and labels
4. **Annotation**: Supervision library draws boxes and labels on the image
5. **Display**: Annotated image is shown to the user

## 🐛 Troubleshooting

### Camera Not Found
```
Error: Could not open camera.
```
- Ensure your webcam is connected and not in use by another application
- Try using a different camera index in `capture.py`

### API Key Issues
```
Error: Invalid API key
```
- Verify your Google Gemini API key is correct
- Check that your API has access to the Gemini models
- Ensure the API quota has not been exceeded

### Image Processing Errors
```
Error during image capture or detection
```
- Ensure the image file is not corrupted
- Check that all dependencies are correctly installed
- Verify adequate disk space for image storage

## 🚀 Future Enhancements

- [ ] Real-time video stream detection (continuous processing)
- [ ] Multiple object tracking across frames
- [ ] Adjustable detection confidence thresholds
- [ ] Save detection results to JSON/CSV
- [ ] Batch processing for multiple images
- [ ] GUI interface for easier control
- [ ] Support for different AI models (Claude, OpenAI, etc.)
- [ ] Performance optimization and caching
- [ ] Configuration file support (.env or config.json)

## 📝 License

This project is provided as-is for educational and development purposes.

## 👨‍💻 Authors

Created for AI-powered computer vision experimentation with Google Gemini.

## 🤝 Contributing

Feel free to modify and extend this project:
- Enhance the detection prompt for better accuracy
- Add more visualization options
- Optimize performance for faster processing
- Support additional image sources

## 📚 Resources

- [Google Gemini API Documentation](https://ai.google.dev/)
- [Supervision Library](https://github.com/roboflow/supervision)
- [OpenCV Documentation](https://docs.opencv.org/)
- [Pillow Documentation](https://pillow.readthedocs.io/)

---

**Note**: This project demonstrates the integration of modern AI capabilities with computer vision. Ensure you comply with all relevant API terms of service and privacy regulations when using this tool.
