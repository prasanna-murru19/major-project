from transformers import AutoTokenizer, AutoModelForCausalLM
import torch

# Small model for local CPU use
MODEL_NAME = "distilgpt2"

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)
model = AutoModelForCausalLM.from_pretrained(MODEL_NAME)


def generate_text(prompt: str, max_new_tokens: int = 60):
    inputs = tokenizer(prompt, return_tensors="pt")
    outputs = model.generate(
        **inputs,
        max_new_tokens=max_new_tokens,
        temperature=0.7,
        do_sample=True,
        top_p=0.9
    )
    result = tokenizer.decode(outputs[0], skip_special_tokens=True)
    return result


# ai_text.py

def process_text(text: str):
    return {
        "emotion": "sadness",
        "tempo": 60,
        "instrument": "piano",
        "genre": "lofi",
        "scale": "minor"
    }
