from transformers import BlipProcessor, BlipForConditionalGeneration
import torch

MODEL_NAME = "Salesforce/blip-image-captioning-base"

processor = BlipProcessor.from_pretrained(MODEL_NAME)

model = BlipForConditionalGeneration.from_pretrained(
    MODEL_NAME,
    torch_dtype=torch.float32
)

model = model.to("cpu")

def get_model():
    return model, processor