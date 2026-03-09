# 🤖 AI Image Caption & Tag Generator

## 📌 Project Overview

This project is a **Multimodal AI Image Understanding System** that automatically generates **captions, tags, and category labels** from an uploaded image.

The application uses a **Vision-Language Model (VLM)** to analyze visual content and convert it into meaningful text.

Users upload an image through a **Streamlit web interface**, and the AI system processes the image to produce structured outputs including:

* Image Caption
* Keyword Tags
* Image Category

The system is optimized to run on **CPU-based systems**, making it accessible without requiring a GPU.

---

# 🚀 Features

✔ Automatic **image caption generation**
✔ Extracts **relevant keyword tags**
✔ Predicts **image category**
✔ Clean **interactive Streamlit UI**
✔ Optimized for **CPU environments**
✔ Faster model loading using **Streamlit caching**
✔ Stopword filtering for **cleaner tags and categories**

---

# 🧠 Model Used

This project uses a **Vision-Language Model for image captioning**.

Model:

Salesforce/blip-image-captioning-base

This model combines:

**Vision Encoder**

* Extracts visual features from the image

**Language Model**

* Generates descriptive captions from image features

This lightweight model is suitable for **CPU-based machines** and avoids crashes caused by heavier models.

---

# 🏗 System Architecture

Image Upload
↓
Image Preprocessing
↓
Vision-Language Model (BLIP)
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

The application provides a **modern Streamlit UI** with:

* Image preview
* Caption display
* Tag extraction
* Category prediction
* Interactive analysis button

The interface uses a **two-column layout** for improved readability.

---

# 📂 Project Structure

```
qwen-image-caption-generator
│
├── app.py
├── config.py
├── requirements.txt
├── README.md
│
├── models
│   └── qwen_model.py
│
├── utils
│   ├── caption_generator.py
│   └── parser.py
│
├── data
│   └── sample_images
│
└── outputs
    └── results.json
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```
git clone https://github.com/yourusername/qwen-image-caption-generator.git
cd qwen-image-caption-generator
```

## 2️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

# ▶️ Run the Application

Start the Streamlit application:

```
streamlit run scripts/app.py
```

Then open the browser:

```
http://localhost:8501
```

Upload an image and click **Analyze Image**.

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

To improve performance on CPU systems:

**Streamlit Model Caching**

The model is cached using:

```
@st.cache_resource
```

This prevents the model from reloading every time the application refreshes.

**Stopword Filtering**

Common words such as:

```
a, the, in, on, at
```

are removed from tags to produce cleaner results.

---

# 🛠 Technologies Used

* Python
* Hugging Face Transformers
* Streamlit
* Pillow
* Vision-Language Models
* Prompt Engineering

---

# 🎯 Applications

This project can be used for:

* Automatic dataset labeling
* Image content analysis
* AI-based image search
* Media content tagging
* Social media automation
* AI-powered image indexing

---

# 👨‍💻 Author

Developed as part of an **AI portfolio project** demonstrating skills in:

* Multimodal AI
* Vision-Language Models
* Prompt Engineering
* AI Application Development
* Building AI-powered web applications
