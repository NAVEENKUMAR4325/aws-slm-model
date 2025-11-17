import os
from tokenizers import ByteLevelBPETokenizer

TOKENIZER_DIR = "tokenizer"
CORPUS_FILE = "data/processed/aws_corpus.txt"

os.makedirs(TOKENIZER_DIR, exist_ok=True)

# Train tokenizer using tokenizers library only
tokenizer = ByteLevelBPETokenizer()
tokenizer.train(
    files=[CORPUS_FILE],
    vocab_size=16000,
    min_frequency=2,
    special_tokens=["<s>", "<pad>", "</s>", "<unk>", "<mask>"],
)

# Save vocab.json & merges.txt
tokenizer.save_model(TOKENIZER_DIR)

print("Tokenizer (vocab.json + merges.txt) saved successfully!")
