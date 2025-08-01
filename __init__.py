from .caption_to_music_prompt import CaptionToMusicPromptLLM

NODE_CLASS_MAPPINGS = {
    "CaptionToMusicPromptLLM": CaptionToMusicPromptLLM
}

NODE_DISPLAY_NAME_MAPPINGS = {
    "CaptionToMusicPromptLLM": "Caption → Music Prompt (LLM)"
}

__all__ = ['NODE_CLASS_MAPPINGS', 'NODE_DISPLAY_NAME_MAPPINGS']

