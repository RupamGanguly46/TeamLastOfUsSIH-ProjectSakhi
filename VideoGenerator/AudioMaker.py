import os
from dotenv import load_dotenv
from elevenlabs import ElevenLabs, VoiceSettings

# Load API key
load_dotenv()
api_key = os.getenv("ELEVENLABS_API_KEY")

# Initialize client
client = ElevenLabs(api_key=api_key)

def text_to_speech(text, voice_id="21m00Tcm4TlvDq8ikWAM"):  # default voice_id (Rachel)
    response = client.text_to_speech.convert(
        voice_id=voice_id,
        text=text,
        model_id="eleven_multilingual_v2",
        output_format="mp3_22050_32",
        voice_settings=VoiceSettings(
            stability=0.2,
            similarity_boost=0.8,
            style=0.0,
            use_speaker_boost=True,
        ),
    )

    filename = "pratham.mp3"
    with open(filename, "wb") as f:
        for chunk in response:
            if chunk:
                f.write(chunk)

    print(f"✅ Saved speech to {filename}")

if _name_ == "_main_":
    sample_text = "Hello! My name is pratham and I have a problem of mental health, so how should I resolve it so that I can move on in my life"
    text_to_speech(sample_text)