import os
import math
from datasets import Dataset
from transformers import (
    GPT2Config,
    GPT2LMHeadModel,
    GPT2TokenizerFast,
    DataCollatorForLanguageModeling,
    Trainer,
    TrainingArguments,
)

CORPUS_FILE = "data/processed/aws_corpus.txt"
TOKENIZER_DIR = "tokenizer"
MODEL_DIR = "model"


def load_texts(path):
    with open(path, "r", encoding="utf-8") as f:
        text = f.read()
    docs = [t.strip() for t in text.split("\n\n") if t.strip()]
    return docs


def main():
    os.makedirs(MODEL_DIR, exist_ok=True)

    print("Loading custom tokenizer...")
    tokenizer = GPT2TokenizerFast(
        vocab_file=f"{TOKENIZER_DIR}/vocab.json",
        merges_file=f"{TOKENIZER_DIR}/merges.txt",
        bos_token="<s>",
        eos_token="</s>",
        unk_token="<unk>",
        pad_token="<pad>",
    )

    print("Tokenizer loaded successfully!")

    print("Loading corpus...")
    texts = load_texts(CORPUS_FILE)
    dataset = Dataset.from_dict({"text": texts})

    print("Tokenizing dataset...")
    def tokenize_function(examples):
        return tokenizer(examples["text"])

    tokenized = dataset.map(
        tokenize_function,
        batched=True,
        remove_columns=["text"]
    )

    block_size = 256

    print("Grouping tokens into sequences...")
    def group_texts(examples):
        concatenated = {k: sum(examples[k], []) for k in examples.keys()}
        total_length = len(concatenated["input_ids"])
        total_length = (total_length // block_size) * block_size

        result = {
            k: [t[i:i + block_size] for i in range(0, total_length, block_size)]
            for k, t in concatenated.items()
        }
        result["labels"] = result["input_ids"].copy()
        return result

    lm_dataset = tokenized.map(group_texts, batched=True)

    print("Splitting train/eval...")
    split = lm_dataset.train_test_split(test_size=0.05)
    train_dataset = split["train"]
    eval_dataset = split["test"]

    print("Creating GPT-2 small config...")
    config = GPT2Config(
        vocab_size=tokenizer.vocab_size,
        n_positions=block_size,
        n_ctx=block_size,
        n_embd=512,
        n_layer=6,
        n_head=8,
        bos_token_id=tokenizer.bos_token_id,
        eos_token_id=tokenizer.eos_token_id,
        pad_token_id=tokenizer.pad_token_id,
    )

    print("Initializing model...")
    model = GPT2LMHeadModel(config)

    data_collator = DataCollatorForLanguageModeling(
        tokenizer=tokenizer,
        mlm=False
    )

    print("Starting training... (this may take a while)")
    training_args = TrainingArguments(
        output_dir=MODEL_DIR,
        overwrite_output_dir=True,
        num_train_epochs=2,
        per_device_train_batch_size=2,
        per_device_eval_batch_size=2,
        gradient_accumulation_steps=8,
        learning_rate=3e-4,
        warmup_steps=100,
        weight_decay=0.01,
        logging_steps=50,

        # OLD VERSIONS REQUIRE THESE:
        eval_steps=200,
        save_steps=200,
        save_total_limit=2,

        report_to=None,
    )

    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_dataset,
        eval_dataset=eval_dataset,
        data_collator=data_collator,
    )

    trainer.train()

    print("Saving model and tokenizer...")
    trainer.save_model(MODEL_DIR)
    tokenizer.save_pretrained(MODEL_DIR)

    print("Evaluating model...")
    eval_results = trainer.evaluate()
    eval_loss = eval_results["eval_loss"]
    perplexity = math.exp(eval_loss)

    print("\n============== RESULTS ==============")
    print(f"Eval Loss: {eval_loss:.4f}")
    print(f"Perplexity: {perplexity:.2f}")
    print("=====================================\n")


if __name__ == "__main__":
    main()
