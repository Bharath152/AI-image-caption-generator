# 🤖 AI Image Caption & Tag Generator

## 📌 Project Overview

This project is a **Multimodal AI Image Understanding System** that automatically generates **captions, tags, and category labels** from an uploaded image.

The system uses a **Vision-Language Model (VLM)** to analyze visual content and generate meaningful text descriptions.

Users can upload an image through a simple **Streamlit web interface**, and the system will analyze the image and produce structured outputs including:

* Image Caption
* Keyword Tags
* Image Category

The application is optimized to run on **CPU-based systems**, making it lightweight and easy to deploy.

---

# 🚀 Features

• 📝 Automatic **image caption generation**
• 🏷 Extraction of **relevant keyword tags**
• 📂 **Image category prediction**
• 🌐 Simple **interactive web interface**
• ⚡ Optimized to run on **CPU systems**
• 🎯 Clean tag generation using **stopword filtering**

---

# 🧠 Model Used

This project uses the Vision-Language Model:

**Salesforce/blip-image-captioning-base**

BLIP stands for:

**Bootstrapping Language-Image Pretraining**

It combines computer vision and natural language processing to generate natural language descriptions from images.

Developed by: **Salesforce Research**

The model architecture includes:

**Vision Encoder**
Extracts visual features from the image.

**Language Decoder**
Generates descriptive captions from the visual features.

This lightweight model allows the project to run efficiently even on **CPU-only environments**.

---

# 🏗 System Architecture

Image Upload
↓
Image Preprocessing
↓
BLIP Vision-Language Model
↓
Caption Generation
↓
Tag Extraction & Stopword Filtering
↓
Category Prediction
↓
Structured Output

---

# 🖥 User Interface

The application provides a **Streamlit-based web interface** where users can:

1. Upload an image
2. Preview the uploaded image
3. Click **Analyze Image**
4. View generated caption, tags, and category

The UI uses a **two-column layout** for better readability.

---

# 📂 Project Structure

```
ai-image-caption-generator
QWEN_DETECTOR
│
├── images
│   
│
├── models
│   └── blip_model.py
│
├── output
│
├── scripts
│   ├── app.py
│   ├── config.py
│   └── requirements.txt
│
├── utils
│   ├── __init__.py
│   ├── caption_generator.py
│   └── parser.py
│
├── .gitignore
└── README.md

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/ai-image-caption-generator.git
cd ai-image-caption-generator
```

## 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Start the Streamlit application:

```
streamlit run app.py
```

Then open the browser:

```
http://localhost:8501
```

Upload an image and click **Analyze Image** to generate results.

---

# 📊 Example Output

### Input Image

Dog playing in a park

### Output

Caption

```
a brown dog playing with a ball in a grassy park
```

Tags

```
dog, park, grass, pet, playing
```

Category

```
animal
```

---

# ⚡ Performance Optimizations

### Model Caching

The model is cached using Streamlit to prevent reloading on every refresh:

```
@st.cache_resource
```

This significantly improves application startup speed.

---

### Stopword Filtering

Common words such as:

```
a, an, the, in, on, at
```

are removed when generating tags and categories to produce **cleaner and more meaningful outputs**.

---

# 🛠 Technologies Used

• Python
• Hugging Face Transformers
• PyTorch
• Streamlit
• Pillow
• Vision-Language Models

---

# 🎯 Applications

This system can be used for:

• Automatic dataset labeling
• Image content analysis
• AI-powered image search
• Media content tagging
• Social media automation
• Content indexing systems

---

# 👨‍💻 Author

Developed as part of an **AI portfolio project** demonstrating skills in:

• Multimodal AI
• Vision-Language Models
• Prompt Engineering
• AI Application Development
• Building AI-powered web applications
