# HW6 Speech and Audio: Voicing the Courier Video (Track B)

The L05 courier video with an AI-generated voice-over: 3 short lines, one per shot, over the sound Veo generated with the video

Voice: Kokoro-82M (open weights, Apache-2.0, run locally), compared with Gemini 3.8 Flash TTS in Google AI Studio

Result: −14.3 LUFS, −1.2 dBTP, all script lines found in the speech-to-text transcript

Label: AI-generated voice, AI-generated video and background sound

## final_voiced.mp4

## Loudness meter (measured on the MP4)

## Files

- [script.md](script.md): script, spoken text, timing, key words
- [audio_spec.md](audio_spec.md): voices, settings, mix chain, cost
- [audio_qa.md](audio_qa.md): voice comparison, script vs transcript, slide 18 checklist
- [transcript.txt](transcript.txt): speech-to-text of the exported MP4 (Whisper small)
- [audio/README.md](audio/README.md): voice lines (both services), voice track, background, mix

Note: the web upload of binary files to this repository returns HTTP 400, so the video, the meter image and the audio files (as `audio.zip`) are embedded as GitHub attachments
