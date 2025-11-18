# 🌟 AWS Domain-Specific Small Language Model (SLM)
### _Custom GPT-2 Trained From Scratch on AWS Documentation_  
By **Naveen Kumar E**

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.11-blue?logo=python" />
  <img src="https://img.shields.io/badge/Transformers-4.x-orange?logo=huggingface" />
  <img src="https://img.shields.io/badge/PyTorch-2.x-red?logo=pytorch" />
  <img src="https://img.shields.io/badge/AWS-Domain%20LLM-yellow?logo=amazonaws" />
  <img src="https://img.shields.io/badge/Status-Completed-brightgreen" />
</p>

---

# 🚀 Project Overview

This project demonstrates the full end-to-end creation of a **Small Language Model (SLM)** trained **from scratch** using a **GPT-2 architecture**, specialized for AWS cloud documentation.

The model is trained exclusively on content scraped from:

- Amazon ECS  
- AWS Lambda  
- Amazon EC2  
- Application Load Balancer (ALB)  
- Amazon API Gateway  
- Amazon RDS  

The result is a **domain-specialized language model** that generates coherent AWS-style technical documentation.

---

# 🎯 Key Highlights

- ✔ Custom GPT-2 model trained from scratch  
- ✔ AWS domain-specific text corpus (scraped using Playwright)  
- ✔ Custom Byte-Level BPE Tokenizer  
- ✔ CPU-friendly training pipeline  
- ✔ Perplexity ~4.22  
- ✔ High-quality AWS-style text generation  
- ✔ Modular, clean, production-ready codebase  

---

# 🧩 Architecture

+------------------------------+
| 1. Web Scraper (Playwright) |
+------------------------------+
|
v
+------------------------------+
| 2. Raw Text Cleaner |
+------------------------------+
|
v
+------------------------------+
| 3. Corpus Builder |
+------------------------------+
|
v
+------------------------------+
| 4. Tokenizer (BPE) |
+------------------------------+
|
v
+------------------------------+
| 5. GPT-2 Training From Scratch|
+------------------------------+
|
v
+------------------------------+
| 6. Evaluation & Generation |
+------------------------------+

yaml
Copy code

---

# 📂 Project Structure

aws_slm_project/
│
├── data/
│ ├── raw/ # Scraped AWS docs
│ └── processed/ # Cleaned corpus
│
├── tokenizer/ # Custom BPE tokenizer
│
├── model/ # Trained GPT-2 model
│
├── scripts/
│ ├── scrape_aws.py
│ ├── build_corpus.py
│ ├── train_tokenizer.py
│ ├── train_gpt2_small.py
│ └── eval_and_sample.py
│
└── README.md

yaml
Copy code

---

# 🕸️ 1. Scraping AWS Documentation

AWS Docs use dynamic JS rendering → **Playwright** scraper is used.

Run:

```bash
python scripts/scrape_aws.py
Features:

Headless Chromium browser

Link extraction & crawling

Clean text extraction from rendered HTML

🧹 2. Build Corpus
Merge & clean all scraped text:

bash
Copy code
python scripts/build_corpus.py
Output:
data/processed/aws_corpus.txt

🔡 3. Train Tokenizer
Custom BPE tokenizer:

bash
Copy code
python scripts/train_tokenizer.py
Outputs:

bash
Copy code
tokenizer/vocab.json  
tokenizer/merges.txt
🧠 4. Train GPT-2 Small (Scratch)
Model hyperparameters:

Layers: 6

Heads: 8

Hidden size: 512

Vocab size: 16000

Max length: 256

Train:

bash
Copy code
python scripts/train_gpt2_small.py
📊 Final Metrics
yaml
Copy code
Eval Loss: 1.4388
Perplexity: 4.22
Excellent for AWS technical text!

✨ 5. Evaluate & Generate Text
bash
Copy code
python scripts/eval_and_sample.py
Example Output
powershell
Copy code
Amazon ECS allows you to run and scale containerized applications using EC2 or Fargate launch types...
📸 Screenshots
(Add these images to your GitHub repo inside /docs folder)

bash
Copy code
docs/training_progress.png  
docs/generation_sample.png
🛠 Installation
Create virtual environment
bash
Copy code
python -m venv venv
.\venv\Scripts\activate
Install dependencies
bash
Copy code
pip install -r requirements.txt
Install Playwright browser
bash
Copy code
playwright install chromium
🧪 Usage Example
Modify the prompt inside eval_and_sample.py:

python
Copy code
prompt = "Explain what Amazon ECS is used for:"
Run:

bash
Copy code
python scripts/eval_and_sample.py
🔧 Future Enhancements (Optional)
I can generate any of these if needed:

✔ Gradio UI

✔ FastAPI inference server

✔ Upload to HuggingFace Hub

✔ Convert to ONNX for fast inference

✔ Finetuning extension

🙋‍♂️ Author
Naveen Kumar E
Junior Cloud Engineer | AI/ML Engineer
AWS | PyTorch | Transformers | NLP | MLOps

⭐ Support
If you find this project useful, please ⭐ the repository!

yaml
Copy code

