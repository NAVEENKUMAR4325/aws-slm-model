import os
import re
from glob import glob

RAW_DIR = "data/raw"
OUT_DIR = "data/processed"
os.makedirs(OUT_DIR, exist_ok=True)

OUT_FILE = os.path.join(OUT_DIR, "aws_corpus.txt")


def clean_text(text):
    text = re.sub(r"\s+", " ", text)

    boilerplate = [
        r"© \d{4} Amazon Web Services, Inc\. or its affiliates\. All rights reserved\.",
        r"Amazon Web Services General Reference"
    ]
    for pat in boilerplate:
        text = re.sub(pat, " ", text, flags=re.IGNORECASE)

    return re.sub(r"\s+", " ", text).strip()


def main():
    files = glob(os.path.join(RAW_DIR, "*.txt"))
    print(f"Found {len(files)} scraped files.")

    with open(OUT_FILE, "w", encoding="utf-8") as out:
        for fpath in files:
            with open(fpath, "r", encoding="utf-8") as f:
                txt = clean_text(f.read())

            if len(txt.split()) < 100:
                continue

            out.write(txt + "\n\n")

    print("Corpus built at:", OUT_FILE)


if __name__ == "__main__":
    main()
