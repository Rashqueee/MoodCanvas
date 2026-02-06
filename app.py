import streamlit as st
import io
import csv
import os
from datetime import datetime
from src.emotion_mapper import EmotionMapper
from src.generator import ImageGenerator
from src.evaluator import EmotionEvaluator

if "image" not in st.session_state:
    st.session_state.image = None
if "final_prompt" not in st.session_state:
    st.session_state.final_prompt = None
if "score" not in st.session_state:
    st.session_state.score = None

st.set_page_config(
    page_title="Mood Canvas",
    layout="centered"
)

st.title("Mood Canvas")
st.markdown(
    "Generate images from text prompts with **explicit emotional control** "
    "using Stable Diffusion."
)

os.makedirs("outputs/generated_images", exist_ok=True)
os.makedirs("outputs/evaluation", exist_ok=True)

def log_evaluation(prompt, emotion, score):
    file_path = "outputs/evaluation/evaluation.csv"
    file_exists = os.path.exists(file_path)

    with open(file_path, "a", newline="") as f:
        writer = csv.writer(f)
        if not file_exists:
            writer.writerow(["prompt", "emotion", "score"])
        writer.writerow([prompt, emotion, score])

@st.cache_resource
def load_models():
    mapper = EmotionMapper()
    generator = ImageGenerator()
    evaluator = EmotionEvaluator()
    return mapper, generator, evaluator

mapper, generator, evaluator = load_models()

prompt = st.text_input(
    "📝 Text Prompt",
    value="Cinematic scene with realistic lighting and shadows"
)

emotion = st.selectbox(
    "🎭 Emotion",
    ["joy", "sadness", "anger", "fear", "calm"]
)

emotion_descriptions = {
    "joy": "A joyful and uplifting scene filled with bright colors and happiness.",
    "sadness": "A melancholic and somber scene with muted tones and a sense of loss.",
    "anger": "An intense and fiery scene with bold colors and dynamic elements.",
    "fear": "A dark and eerie scene with shadows and a sense of suspense.",
    "calm": "A peaceful and serene scene with soft colors and gentle lighting."
}

if st.button("Generate Image"):
    with st.spinner("Generating image..."):
        final_prompt = mapper.build_prompt(prompt, emotion)
        image = generator.generate(final_prompt)
        score = evaluator.compute_similarity(image, emotion_descriptions[emotion])

    st.session_state.image = image
    st.session_state.final_prompt = final_prompt
    st.session_state.score = score

    log_evaluation(prompt, emotion, score)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    image.save(f"outputs/generated_images/{emotion}_{timestamp}.png")

if st.session_state.image is not None:
    st.image(st.session_state.image)

    image_buffer = io.BytesIO()
    st.session_state.image.save(image_buffer, format="PNG")
    image_buffer.seek(0)

    st.download_button(
        "⬇️ Download",
        data=image_buffer.getvalue(),
        file_name=f"{emotion}_image.png",
        mime="image/png"
    )