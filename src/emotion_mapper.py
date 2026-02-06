import json

class EmotionMapper:
    def __init__(self):
        with open("data/emotion_keywords.json") as f:
            self.emotions = json.load(f)

    def build_prompt(self, base_prompt, emotion):
        keywords = ", ".join(self.emotions[emotion])
        return f"{base_prompt}, {keywords}"