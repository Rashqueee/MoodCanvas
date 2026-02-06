import torch
from diffusers import StableDiffusionPipeline

class ImageGenerator:
    def __init__(self):
        self.pipe = StableDiffusionPipeline.from_pretrained(
            "runwayml/stable-diffusion-v1-5",
            torch_dtype=torch.float16
        ).to("cuda")

    def generate(self, prompt, seed=42):
        generator = torch.Generator("cuda").manual_seed(seed)
        image = self.pipe(
            prompt,
            num_inference_steps=30,
            guidance_scale=7.5,
            generator=generator
        ).images[0]
        return image