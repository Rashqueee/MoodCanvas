# Mood Canvas — Emotion-Controlled Text-to-Image Generation

![Cover](cover.png)

**Mood Canvas** is an Emotion-Controlled Text-To-Image Generation application that allows users to generate images from text prompts with explicit emotion control. This project combines **Computer Vision** (image generation with stable diffusion) and **NLP** (emotion-guided prompting and CLIP-based evaluation).

## 📋 Project Overview

The project pipeline consists of four main stages:

1. **Emotion Mapping**: Mapping high-level emotions (e.g., joy, sadness) to emotion-specific visual keywords.
2. **Image Generation**: Generating images from text prompts using Stable Diffusion with emotion-augmented prompts.
3. **Evaluation**: Measuring the alignment between the generated image and the target emotion using image–text similarity.
4. **Application Layer**: Providing an interactive web interface for generation, evaluation, and download.

## 📂 Project Structure

* **`data/`**: Contains emotion-related resources.

  * `emotion_keyword.json`: Mapping between emotions and visual keywords.
* **`src/`**: Core application logic.

  * `emotion_mapper.py`: Builds emotion-augmented prompts.
  * `generator.py`: Handles Stable Diffusion image generation.
  * `evaluator.py`: Computes image–emotion similarity scores.
* **`outputs/`**: Runtime-generated outputs (auto-created at runtime).

  * `generated_images/`: Saved generated images.
  * `evaluation/`: CSV logs of evaluation results.
* **`app.py`**: Streamlit application entry point.
* **`requirements.txt`**: List of Python dependencies required to run the project.

## 🛠️ Tech Stack

* **Python**: Core programming language.
* **PyTorch**: Deep learning framework.
* **Diffusers (Stable Diffusion)**: Text-to-image generation.
* **CLIP**: Image–text similarity for emotion evaluation.
* **Streamlit**: Interactive web application framework.

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/username/mood-canvas.git
cd mood-canvas
```

### 2. Install Dependencies

Make sure you have Python installed. It is recommended to use a virtual environment.

**Install PyTorch with CUDA support:**

```bash
pip install torch --index-url https://download.pytorch.org/whl/cu118
```

**Install remaining dependencies:**

```bash
pip install -r requirements.txt
```

### 3. Usage

Run the Streamlit application:

```bash
streamlit run app.py
```

The app will be available at:

```
http://localhost:8501
```

## 📊 Features

* **Emotion-Controlled Generation**: Generate images conditioned on explicit emotional states.
* **Prompt Augmentation**: Emotion-aware visual keyword injection.
* **Automatic Evaluation**: Image–emotion similarity scoring.
* **Auto Logging**: Evaluation results stored in CSV format.
* **Download Support**: Generated images can be downloaded with timestamped filenames.

## 🤝 Contributing

Contributions are welcome! If you have ideas for improving emotion control, evaluation methods, or model performance, feel free to open an issue or submit a pull request.