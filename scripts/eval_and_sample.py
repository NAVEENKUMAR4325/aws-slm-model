import torch
from transformers import GPT2LMHeadModel, GPT2TokenizerFast

MODEL_DIR = "model"

def load_model():
    print("Loading model and tokenizer...")
    tokenizer = GPT2TokenizerFast.from_pretrained(
        MODEL_DIR,
        bos_token="<s>",
        eos_token="</s>",
        unk_token="<unk>",
        pad_token="<pad>"
    )

    model = GPT2LMHeadModel.from_pretrained(MODEL_DIR)
    model.eval()

    if torch.cuda.is_available():
        model.to("cuda")
        print("Using GPU!")
    else:
        print("Using CPU.")

    return tokenizer, model


def generate_text(prompt, tokenizer, model, max_length=200,
                  temperature=0.8, top_p=0.95, top_k=50):
    
    print("\n=== Generating Text ===")
    print(f"Prompt: {prompt}\n")

    inputs = tokenizer(prompt, return_tensors="pt")

    if torch.cuda.is_available():
        inputs = {k: v.to("cuda") for k, v in inputs.items()}

    output = model.generate(
        **inputs,
        max_length=max_length,
        do_sample=True,
        temperature=temperature,
        top_p=top_p,
        top_k=top_k,
        pad_token_id=tokenizer.pad_token_id,
        eos_token_id=tokenizer.eos_token_id,
    )

    text = tokenizer.decode(output[0], skip_special_tokens=True)
    print("=== Generated Output ===\n")
    print(text)
    print("\n========================\n")

    return text


def main():
    tokenizer, model = load_model()

    # You can edit the prompt here:
    prompt = "Explain what Amazon ECS is used for:"
    
    generate_text(prompt, tokenizer, model)


if __name__ == "__main__":
    main()
