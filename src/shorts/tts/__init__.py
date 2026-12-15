"""Proveedores de TTS intercambiables. Todos devuelven audio + tiempos por palabra."""
from .base import TTSProvider, TTSResult, Word


def get_provider(name: str, **kwargs) -> TTSProvider:
    name = name.lower()
    if name == "edge":
        from .edge import EdgeTTS
        return EdgeTTS(**kwargs)
    if name == "openai":
        from .openai_tts import OpenAITTS
        return OpenAITTS(**kwargs)
    if name == "elevenlabs":
        from .elevenlabs import ElevenLabsTTS
        return ElevenLabsTTS(**kwargs)
    if name == "pregrabada":
        from .pregrabada import PregrabadaTTS
        return PregrabadaTTS(**kwargs)
    if name == "dummy":
        from .dummy import DummyTTS
        return DummyTTS(**kwargs)
    raise ValueError(f"TTS desconocido: {name}. Opciones: edge, pregrabada, openai, elevenlabs, dummy")


__all__ = ["get_provider", "TTSProvider", "TTSResult", "Word"]
