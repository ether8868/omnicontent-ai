# 🚀 OmniContent-AI

OmniContent-AI is a lightweight, AI-powered CLI tool designed to automate multi-channel content creation. By simply inputting a single topic, it instantly generates a highly engaging YouTube video script and an SEO-optimized blog post using the OpenAI API.

## ✨ Features
* Video Script Generation: Creates structured YouTube scripts including hooks, main content, call-to-actions, and visual/subtitle cues.
* SEO Blog Generation: Produces Markdown-formatted blog posts tailored for search engine optimization (with proper H2/H3 tags).
* Developer Friendly: Easy to integrate into existing automated workflows (e.g., n8n, custom cron jobs) via the CLI.

## 🛠 Prerequisites
* Python 3.8+
* OpenAI API Key

## 🚀 Installation & Usage

1. Clone the repository:
   ```bash
   git clone https://github.com/ether8868/omnicontent-ai.git
   cd omnicontent-ai
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Environment Setup.
   Create a .env file in the root directory and add your OpenAI API key:
   ```text
   OPENAI_API_KEY=your_api_key_here
   ```

4. Run the application:
   ```bash
   python main.py "Your Content Topic"
   ```
   *Generated files will be saved in the /outputs directory as Markdown (.md) files.*

## 📜 License
This project is licensed under the MIT License.