
import streamlit as st
from transformers import BlipProcessor, BlipForConditionalGeneration

@st.cache_resource
def load_model():
    processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
    model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")
    return processor, model

processor, model = load_model()

processor = BlipProcessor.from_pretrained("Salesforce/blip-image-captioning-base")
model = BlipForConditionalGeneration.from_pretrained("Salesforce/blip-image-captioning-base")


def generate_caption(image):

    inputs = processor(image, return_tensors="pt")
    outputs = model.generate(**inputs)

    caption = processor.decode(outputs[0], skip_special_tokens=True)

    stopwords = ["a", "an", "the", "in", "on", "at", "down", "up", "of"]

    words = caption.lower().replace(",", "").split()

    filtered_words = [w for w in words if w not in stopwords]

    tags = list(set(filtered_words))

    category = filtered_words[0] if filtered_words else "unknown"

    return {
        "caption": caption,
        "tags": ", ".join(tags),
        "category": category
    }