# HW6 Speech and Audio: Voicing the Courier Video (Track B)

The L05 courier video with an AI-generated voice-over: 3 short lines, one per shot, over the sound Veo generated with the video

Voice: Kokoro-82M (open weights, Apache-2.0, run locally), compared with Gemini 3.8 Flash TTS in Google AI Studio

Result: −14.3 LUFS, −1.2 dBTP, all script lines found in the speech-to-text transcript

Label: AI-generated voice, AI-generated video and background sound

## final_voiced.mp4
https://github.com/user-attachments/assets/e0cec6ed-b9c6-4785-9e56-2f326fb18af5


## Loudness meter (measured on the MP4)
<img width="1280" height="780" alt="loudness_meter" src="https://github.com/user-attachments/assets/9157c9d9-1f19-48cc-b719-cfdf7a4a1703" />


## Files

- [script.md](script.md): script, spoken text, timing, key words
- [audio_spec.md](audio_spec.md): voices, settings, mix chain, cost
- [audio_qa.md](audio_qa.md): voice comparison, script vs transcript, slide 18 checklist
- [transcript.txt](transcript.txt): speech-to-text of the exported MP4 (Whisper small)
- [audio/README.md](audio/README.md): both voices (Gemini and Kokoro)
