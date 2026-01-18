import os
import random
from dotenv import load_dotenv
from openai import OpenAI
from pathlib import Path

load_dotenv(dotenv_path=Path('.') / '.env')

class StickerLogic:
    def __init__(self):
        key = os.getenv("OPENAI_API_KEY")
        if not key:
            raise ValueError("API Key missing!")
        self.client = OpenAI(api_key=key)

    def get_mood_sticker(self, user_text, used_stickers_dict):
        try:
            # analyze the mood
            prompt = f"حدد المود بكلمة واحدة فقط (متحمس، حزين، غاضب، ساخر): {user_text}"
            response = self.client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[{"role": "user", "content": prompt}]
            )
            mood = response.choices[0].message.content.strip()
            
            # search about the photo
            name_map = {"متحمس": "happy", "حزين": "sad", "غاضب": "angry", "ساخر": "sarcastic"}
            search_word = name_map.get(mood, "sarcastic")
            
            folder = "stickers"
            # get all stickrs with the first word
            all_images = [os.path.join(folder, f) for f in os.listdir(folder) 
                          if f.lower().startswith(search_word) and f.lower().endswith(('.jpg', '.png', '.jpeg'))]
            
            if not all_images:
                return mood, None, used_stickers_dict.get(mood, [])

            # no reapting
            used_list = used_stickers_dict.get(mood, [])
            available = [img for img in all_images if img not in used_list]

            if not available: # if the photo end start from the beginning
                available = all_images
                used_list = []

            chosen = random.choice(available)
            used_list.append(chosen)
            
            return mood, chosen, used_list
            
        except Exception as e:
            print(f"Error: {e}")
            return "ساخر", None, []