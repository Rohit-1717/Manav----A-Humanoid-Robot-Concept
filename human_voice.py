from elevenlabs.client import ElevenLabs
from elevenlabs import play


# Initialize ElevenLabs client
client = ElevenLabs(
    api_key="sk_acce01d7490f2b3014d9363c0242486db937ce0028770006"
)

def human_voice(text: str):
    """
    Convert text to human-like voice and play it.
    """
    response = client.text_to_speech.convert(
        text=text,
        voice_id="JBFqnCBsd6RMkjVDRZzb",   # Rachel's voice, change if you like
        model_id="eleven_multilingual_v2",
        output_format="mp3_44100_128",
    )

    # Combine audio chunks into one byte string
    audio_bytes = b"".join(response)

    # Play audio
    play(audio_bytes)
