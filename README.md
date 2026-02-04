# Persian Story Generator (GPT-2) 🇮🇷✍️

This project is an AI-based Persian story generator. It fine-tunes a pre-trained GPT-2 model (`bolbolzaban/gpt2-persian`) on a custom dataset of 750+ Persian short stories.

## 🌟 Features
- **Web Scraping:** Automatically collects stories from Persian websites.
- **Data Pipeline:** Cleans and merges raw text files into a structured dataset.
- **Fine-Tuning:** Retrains GPT-2 to learn Persian storytelling patterns.
- **Streamlit App:** Interactive UI to generate stories with adjustable creativity settings.

## 🛠️ Installation

1. Clone the repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Persian-Story-Generator.git](https://github.com/YOUR_USERNAME/Persian-Story-Generator.git)

2. Install dependencies:
    pip install -r requirements.txt

🚀 How to Run:
1. Train the Model
    Run the training script to fine-tune the model on your GPU: python train.py  ---> (This will create a ./my_story_model folder)
2. Run the App
Launch the interface:
    streamlit run app.py

🧠 Technical Details
Base Model: bolbolzaban/gpt2-persian

Training Epochs: 10

Dataset Size: ~1.6MB Text

Hardware: Optimized for RTX 4070 (using FP16)

## 🗺️ Project Roadmap

- [x] **Phase 1:** Fine-tune GPT-2 on Persian stories (Completed).
- [x] **Phase 2:** Upgrade to **Llama-3-8B** using QLoRA (Completed).
- [ ] **Phase 3 (In Progress):** Fix Persian grammar issues:
    - [ ] Switch to `Viraint/Llama-3-8B-Instruct-Persian` base model.
    - [ ] Increase LoRA rank (`r=64`) for deeper learning.
    - [ ] Implement `hazm` normalization for dataset cleaning.
- [ ] **Phase 4:** Deploy on Hugging Face Spaces.
