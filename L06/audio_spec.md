# HW6 Audio Spec: voices, settings, mix, cost

Date: 2026-12-07

Input video: `L05/videos/final.mp4` (22.8 s, 3 shots, Veo 3.1 Lite with generated audio)

Label: AI-generated voice. The voice, the background sound and the video are all AI-generated

## Voice 1: Google AI Studio (compared, not used)

| Setting | Value |
|---|---|
| Model | Gemini 3.8 Flash TTS (`gemini-3.8-flash-tts`), web studio, free |
| Mode | one speaker, 3 speech blocks (one per line), no Expression tags |
| Voice | Tavi (library voice: "Quiet and intimate, medium-high pitch") |
| Style | preset "Friendly" in every block |
| Output | one WAV, 24 kHz mono, 11.5 s; cut into 3 lines at the pauses |

## Voice 2: Kokoro (used in the final)

| Setting | Value |
|---|---|
| Model | Kokoro-82M v1.0, ONNX (`kokoro-v1.0.onnx`, `voices-v1.0.bin`), open weights, Apache-2.0 |
| Runtime | `kokoro-onnx` 0.6.1, laptop-class CPU, nothing leaves the machine |
| Voice | `am_michael` (library voice that ships with the model) |
| Settings | `lang="en-us"`, `speed=1.0` |
| Output | 3 WAV files, 24 kHz mono: 3.18 s, 3.26 s, 2.86 s; all 3 lines in about 10 s on CPU |

Choice: Kokoro. Both voices said "417" and "twelve minutes" correctly by speech-to-text; the name "Timur" was mis-transcribed for both (see `audio_qa.md`). By ear the reviewer preferred Kokoro, so it was kept

## Background

| Source | Use | Licence |
|---|---|---|
| Veo 3.1 Lite audio from the L05 clips (rain, bicycle, street, two scene lines in shot 3) | background bed | generated in Google Flow under Google's terms |
| Shot 1 Veo audio | muted (wrong speaker, L05 defect) | — |
| Music | not used | — |

## Mix

1. Each Kokoro line normalized to −16 LUFS, resampled to 48 kHz stereo
2. Lines placed at 1.0 s, 8.6 s and 19.3 s (`adelay`) into one 22.8 s voice track
3. Background ducked under the voice with a sidechain compressor (threshold 0.02, ratio 10, attack 20 ms, release 400 ms), the same idea as Auto Duck in Audacity
4. Voice + ducked background mixed, then two-pass `loudnorm` to −14 LUFS, true peak −1.5 dB
5. Audio muxed with the L05 video (video stream copied, audio AAC 192 kbps) → `final_voiced.mp4`

Measured on the exported MP4 (ffmpeg `ebur128`, true peak): **−14.3 LUFS, −1.2 dBTP**, LRA 7.4 LU. Meter: `loudness_meter.png`

```
ffmpeg -i final.mp4 -vn -ac 2 -ar 48000 background_veo.wav
ffmpeg -i l1.wav -i l2.wav -i l3.wav -filter_complex \
"[0]adelay=1000|1000[a];[1]adelay=8600|8600[b];[2]adelay=19300|19300[c];\
[a][b][c]amix=inputs=3:normalize=0,apad,atrim=0:22.808[v]" -map "[v]" voice_track.wav
ffmpeg -i background_veo.wav -i voice_track.wav -filter_complex \
"[1]asplit[sc][vo];[0][sc]sidechaincompress=threshold=0.02:ratio=10:attack=20:release=400[duck];\
[duck][vo]amix=inputs=2:normalize=0[m]" -map "[m]" premix.wav
ffmpeg -i premix.wav -af loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=...:linear=true mix.wav
ffmpeg -i final.mp4 -i mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k final_voiced.mp4
```

## Check

Speech-to-text of the exported MP4: Whisper small (`faster-whisper` 1.2.1, MIT), local CPU → `transcript.txt`

## Cost

| Step | Tool | Cost |
|---|---|---|
| Voice 1 (3 lines) | Google AI Studio, Gemini 3.8 Flash TTS | $0 (free web studio) |
| Voice 2 (3 lines) | Kokoro-82M, local | $0 per minute (own CPU, setup time) |
| Background | Veo audio already generated in L05 | no extra credits |
| Speech-to-text | Whisper small, local | $0 |
| **Total** | | **$0** |

For reference (slide 17): the same 3 lines (about 140 characters) on ElevenLabs at $0.08 per 1K characters would cost about 1 cent
