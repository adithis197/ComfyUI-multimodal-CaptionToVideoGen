from llama_cpp import Llama  # or your preferred GGUF wrapper

llm = Llama(model_path="/scratch/user/adithis_197/ComfyUI/models/llm_gguf/Llama-3.2-3B-Instruct-uncensored.Q4_K_S.gguf", n_ctx=1024)

class CaptionToMusicPromptLLM:
    @classmethod
    def INPUT_TYPES(cls):
        return {
            "required": {
                "caption": ("STRING", {"forceInput": True}),
                "mood": ("STRING", {"default": ""}),
            }
        }

    RETURN_TYPES = ("STRING", "STRING")
    RETURN_NAMES = ("music_prompt", "detected_mood")
    FUNCTION = "generate_music_prompt"
    CATEGORY = "musicgen"

    def generate_music_prompt(self, caption, mood):
        if not mood.strip():
            mood_prompt = (
                f"Given this image caption:\n"
                f"\"{caption}\"\n\n"
                "What is the dominant emotional mood it evokes? "
                "Respond with a single lowercase word like 'serene', 'tense', 'joyful', 'mysterious', etc."
            )
            response = llm(mood_prompt, max_tokens=200)
            mood = response["choices"][0]["text"].strip().lower()
            print("mood", mood)

        prompt_template = (
            f"Image description:\n\"{caption}\"\n\n"
            f"Generate a detailed music prompt that reflects a {mood} mood for the given image description. "
            "Describe the atmosphere, instruments, genre, and sonic characteristics. "
            "This prompt will be used as input to an AI music generator like MusicGen. "
            "Avoid repeating the original description. Focus only on the sound and musicality.Only return the prompt without any labels or extra explanation."
        )

        output = llm(prompt_template, max_tokens=200)
        print("output:",  output)
        music_prompt = output["choices"][0]["text"].strip()
        print("music prompt:", music_prompt)

        return (music_prompt, mood)

