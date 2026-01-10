from transformers import AutoModelForImageClassification, AutoImageProcessor
from PIL import Image
import torch

# 1) Setup
MODEL_NAME = "chriamue/bird-species-classifier"

# 2) Load Model and Processor (Global to avoid reloading)
try:
    processor = AutoImageProcessor.from_pretrained(MODEL_NAME)
    model = AutoModelForImageClassification.from_pretrained(MODEL_NAME)
except Exception as e:
    print(f"Error loading model: {e}")
    # In a real app we might want to fail harder or handle this better
    processor = None
    model = None

def get_prediction(image_path):
    if model is None or processor is None:
        return "Model not loaded"

    # 3) Load Image
    try:
        image = Image.open(image_path).convert("RGB")
    except Exception as e:
        return f"Error: Image not found or invalid at {image_path}: {e}"

    # 4) Preprocess
    inputs = processor(images=image, return_tensors="pt")

    # 5) Inference
    model.eval()
    with torch.no_grad():
        outputs = model(**inputs)
        logits = outputs.logits
        predicted_class_idx = logits.argmax(-1).item()

    # 6) Get Label
    predicted_label = model.config.id2label[predicted_class_idx]
    
    return predicted_label

if __name__ == "__main__":
    # Test run
    
    print(f"Prediction: {get_prediction(IMAGE_PATH)}")
