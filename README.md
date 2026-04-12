# StickerMood: AI-Powered Mood Analyzer 🤣✨

## 📌 Project Overview
**StickerMood** is an interactive web application that uses Artificial Intelligence to detect a user's mood from text input and responds with a contextually relevant sticker. The app features a vibrant, animated UI and smart logic to ensure variety in the stickers provided, preventing immediate repetition of images.

## 🛠️ Tech Stack
* **Frontend:** `Streamlit` (for the interactive web interface).
* **AI Engine:** `OpenAI GPT-4o-mini` (used for sentiment analysis and mood classification).
* **Backend Logic:** Python (handling image retrieval and session state management).
* **Styling:** Custom CSS for animated gradients and stylized chat bubbles.

## 🧠 Core Logic
The application processes user input through a two-step "Brain" logic:
1. **Mood Analysis:** The text is sent to the OpenAI API to be classified into one of four moods: **Excited (متحمس)**, **Sad (حزين)**, **Angry (غاضب)**, or **Sarcastic (ساخر)**.
2. **Sticker Retrieval:** Based on the classified mood, the system searches the `stickers/` folder for images matching that category and picks one randomly, ensuring that the same sticker isn't shown twice until the entire set for that mood has been exhausted.

## 📂 Repository Structure
* `app.py`: The main Streamlit entry point, handling the UI, chat history, and animations.
* `brain.py`: Contains the `StickerLogic` class responsible for API calls and file system interaction.
* `stickers/`: A directory containing `.jpg`, `.png`, or `.jpeg` files categorized by prefix (e.g., `happy_01.png`, `sad_05.jpg`).
* `.env`: Environment file for storing the `OPENAI_API_KEY`.

## 🚀 Installation & Setup

1. **Clone the repository:**
   ```bash
   git clone <repository-url>

Install dependencies:

Bash
pip install streamlit openai python-dotenv


Configure API Key:
Create a .env file in the root directory and add your key:

مقتطف الرمز
OPENAI_API_KEY=your_openai_api_key_here


Prepare Stickers:
Ensure you have a folder named stickers with images prefixed as happy, sad, angry, or sarcastic.

Run the App:

Bash
streamlit run app.py
🎨 UI Features
Animated Background: A dynamic 45-degree gradient animation for a modern look.

Custom Chat Bubbles: Styled messages with distinct colors for the user and the AI.

Download Feature: Users can download the sticker suggested by the AI directly from the chat interface.

Prepared by: Wanisa Saad

Project: Creative AI Integration with Streamlit   
