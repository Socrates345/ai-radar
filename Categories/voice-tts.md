# Voice, TTS & Transcription

> Personal selection of the best text-to-speech, voice cloning, transcription, and translation tools. Sorted newest first within each section.

### Text-to-Speech & Voice Cloning
#### [Higgs TTS 3.1](https://www.boson.ai/blog/higgs-tts-3-1) — `12.2026` — `online` `api`
Boson AI's TTS for real-time voice agents in 197 languages, with inline tags for emotion, pace and sound effects, voice cloning, and 76 ms from last word to first sound; through Voice Studio and a REST or streaming WebSocket API (OpenAI-SDK compatible), with no open weights announced.
#### [Fish Audio Realtime1-Mini](https://huggingface.co/collections/fishaudio/fish-audio-realtime1-mini) — `12.2026` — `local` `api`
Fish Audio's open-weight full-duplex voice-agent model (35B MoE, 3B active) with tool calling and turn detection; free commercially under $500k revenue, or $1.20 per conversation hour through the API.
#### [GPT-Live-1.2](https://openai.com/index/introducing-gpt-live-1-2/) — `12.2026` — `online` `api`
OpenAI's full-duplex voice model, now with live video and screen sharing; the default voice in paid ChatGPT plans (free users get the Quip variant) and available in the API. *(supersedes GPT-Live)*
#### [Gemini Live Duplex 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-live-duplex-1/) — `12.2026` — `online` `api`
Google's first full-duplex model, which sees, listens and talks at the same time, with 2,000+ voices; in AI Studio and the Live API, mainly optimised for English.
#### [ZONOS3-Mini](https://github.com/Zyphra/ZONOS3-Mini) — `11.2026` — `open-source` `local` `free`
Zyphra's Apache-2.0 sparse-MoE TTS (800M total, 100M active) with zero-shot voice cloning, real-time streaming, and control over accent, age, emotion and pace; runs on a GPU, in the browser via WebGPU, and on phones/laptops through a C++/GGML runtime. *(supersedes Zonos)*
#### [Haru 4B](https://huggingface.co/higurashi-ai/Haru-4B) — `11.2026` — `open-source` `local`
Higurashi's Apache-2.0 full-duplex speech-to-speech model that listens and talks at the same time and handles interruptions and backchannels, in 9 languages; needs ~12 GB of VRAM at BF16 and is released as a pretrained base model.
#### [Sophon-Realtime](https://github.com/adventists-ai/sophon-realtime) — `11.2026` — `open-source` `local`
Apache-2.0 full-duplex voice model (32B brain, Tag, Flash and E2E builds) that picks up tone, stress and emotion, with zero-shot voice cloning from a 3–10 s clip; needs an 80 GB GPU, or 32 GB for the 4-bit Flash build.
#### [Microsoft MAI Realtime 1](https://microsoft.ai/news/introducing-mai-realtime-1/) — `11.2026` — `online` `api` `paid`
Microsoft AI's first speech-to-speech model for real-time voice agents, which handles interruptions and background noise and hands hard turns to a stronger reasoning model; from $0.01 per audio minute, compatible with the OpenAI Realtime API, in limited preview on Foundry.
#### [Fish Audio Live 3](https://fish.audio/live3/) — `11.2026` — `online` `api` `paid`
Fish Audio's full-duplex real-time voice model for voice agents (support calls, bookings, drive-throughs) that you can talk over and interrupt, with voices in 30+ languages; $0.035 per minute until 31.12.2026 (then $0.07), $5 free credit, through their platform, API and Web SDK, no open weights.
#### [VelvetVoice](https://github.com/ysharma3501/VelvetVoice) — `11.2026` — `open-source` `local` `free`
Tiny TTS with voice cloning from a few seconds of audio and voice design from a text description, in "small" (~280 MB) and "mini" (~151 MB) bundles that run 2–20× realtime on CPU and 60–600× on GPU; Apache-2.0 code, CC-BY-4.0 weights.
#### [Dessa](https://block.xyz/dessa) — `10.2026` — `local`
Block's full-duplex speech-to-speech conversational model, trained only on human speech (no text or pretrained models), that listens and talks at the same time; runs locally on a MacBook Pro M4 Max or better; waitlist only for now.
#### [Fish Audio Drama 3](https://huggingface.co/fishaudio/drama-3) — `10.2026` — `local` `api`
Fish Audio's directable TTS (35B MoE, 3B active), with inline tags to control how each line is performed, plus voice cloning; open weights under Fish Audio's own license (free for research and for businesses under $500k revenue), also on the Fish Audio API.
#### [Audio8-TTS-Realistic-Air](https://github.com/Edge0-AI/Audio8_TTS) — `10.2026` — `open-source` `local` `free`
Edge0's 0.6B Apache-2.0 expressive TTS built on Audio8-TTS-Preview, with few-second voice cloning in 23 languages. *(supersedes Audio8-TTS-Preview-0.1b)*
#### [Paradee 1.2](https://github.com/sahilmahendrakar/paradee) — `10.2026` — `local`
8.5 MB TTS model distilled from Kokoro-82M with four voices, small enough to run on a single CPU thread.
#### [Ming-3.0-TTS](https://github.com/inclusionAI/Ming-3.0-tts) — `10.2026` — `open-source` `local`
Ant Group's open-weights speech generation model (0.5B dense, plus a 7.9B-total/1.3B-active MoE) with voice design from text descriptions, voice cloning and director-style controls.
#### [ElevenLabs v4](https://elevenlabs.io/v4) — `09.2026` — `online` `api` `freemium`
ElevenLabs' new-architecture flagship TTS — wider emotional range, stable speaker identity across regenerations, Professional Voice Clones restored, 90+ languages; ships with a v4 Turbo variant (~100ms latency) for voice agents, and debuted #1 on Artificial Analysis' speech arena. *(supersedes ElevenLabs v3)*
#### [AuK](https://github.com/Tencent-Hunyuan/AuK) — `09.2026` — `open-source` `local` `free`
Tencent Hunyuan/SJTU's 1.5B open-source foundational model unifying speech generation, editing, enhancement/separation, and paralinguistic/acoustic editing via natural-language instructions; distilled AuK-Flash variant for 4-step fast inference.
#### [Gemini 3.8 Flash TTS](https://aistudio.google.com/docs/models/gemini-3.8-flash-tts) — `09.2026` — `online` `api` `freemium`
Google's flagship expressive TTS for 130+ languages with multi-speaker dialogue, inline vocal tags (laughs, sighs, pauses), voice design from a text description and consent-based voice replication from a reference recording; through the Gemini API and AI Studio with a free tier, plus a cheaper Flash-Lite TTS variant. *(supersedes Google Gemini TTS)*
#### [IndexTTS-2.5](https://huggingface.co/IndexTeam/IndexTTS-2.5) — `08.2026` — `local` `free`
Zero-shot voice-cloning TTS model (0.8B params) updating IndexTTS2 with Japanese/Spanish/Arabic support, faster inference, and improved phonetic/speed control. *(supersedes IndexTTS2)*
#### [Miso One](https://www.misolabs.ai/) — `06.2026` — `open-source` `free`
YC-backed Miso Labs' 8B-param TTS model billed as the most emotionally expressive voice AI; 110ms latency, infers emotion from context automatically rather than requiring manual emotion tags.
#### [MAI-Voice-2](https://microsoft.ai/news/mai-voice-2/) — `06.2026` — `api` `online` `paid` `platform`
Microsoft AI's in-house TTS model adding zero-shot voice cloning/prompting and expanding from English-only to 15 languages, via Microsoft Foundry.
#### [dots.tts](https://rednote-hilab.github.io/dots.tts-demo/) — `06.2026` — `open-source` `research`
Small, compact TTS model.
#### [WavTTS](https://wavtts.github.io/) — `06.2026` — `open-source` `research`
Clones any voice in seconds for TTS.
#### [GPT-Realtime-2](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) — `05.2026` — `online` `api`
OpenAI's first realtime voice model with GPT-5-class reasoning — listens, reasons, and responds in natural real-time conversation.
#### [Scenema Audio](https://scenema.ai/audio) — `05.2026` — `open-source` `local` `freemium`
Open-source TTS with zero-shot voice cloning, polyglot voice generation, and scene-aware environmental audio; extracted from LTX 2.3.
#### [Dramabox](https://huggingface.co/ResembleAI/Dramabox) — `05.2026` — `open-source` `research`
Dramatic, expressive TTS with full emotion control via text prompts; optional voice cloning from a 10-second reference audio clip.
#### [Microsoft VibeVoice](https://github.com/microsoft/VibeVoice) — `04.2026` — `open-source` `local` `free`
Microsoft's voice generation model; also available as a 0.5B realtime variant.
#### [StepAudio EditX](https://stepaudiollm.github.io/step-audio-editx/) — `03.2026` — `open-source` `research`
Advanced audio editing with voice reconstruction from as little as 5 seconds of vocal input.
#### [TADA (Hume AI)](https://www.hume.ai/blog/opensource-tada) — `03.2026` — `open-source` `free`
Fast open-source voice reproduction that avoids hallucination artifacts.
#### [Fish Audio S2](https://fish.audio/blog/fish-audio-open-sources-s2/) — `03.2026` — `open-source` `free`
Open-source TTS model from Fish Audio.
#### [Qwen3 TTS](https://github.com/QwenLM/Qwen3-TTS) — `02.2026` — `open-source` `local` `free`
Alibaba's flagship TTS; dual-track streaming with 97ms latency and free-form voice design via natural language descriptions.
#### [Pocket TTS (Kyutai)](https://github.com/kyutai-labs/pocket-tts) — `02.2026` — `open-source` `local` `free`
Ultra-compact TTS model designed to run on CPU — no GPU required.
#### [FireRed TTS 2](https://fireredteam.github.io/demos/firered_tts_2/) — `09.2025` — `open-source` `research`
High-quality open-source TTS from FireRed Team.
#### [OmniVoice](https://zhu-han.github.io/omnivoice/) — `09.2025` — `open-source` `research`
Multilingual text-to-speech system scaling coverage to over 600 languages.
#### [Kyutai Delayed Streams](https://github.com/kyutai-labs/delayed-streams-modeling/) — `09.2025` — `open-source` `local` `free`
State-of-the-art open-source TTS from Kyutai Labs.
#### [Octave TTS](https://www.hume.ai/) — `08.2025` — `online`
Hume AI's speech-language model that interprets emotional context for natural prosody — understands *how* to say something, not just what.
#### [KittenTTS](https://github.com/soldier444xd/KittenTTS) — `08.2025` — `open-source` `local` `free`
Ultra-lightweight edge TTS (14M–80M params); CPU-only, no PyTorch dependency, distributed as compiled ONNX with preset voice embeddings.
#### [InfiniteTalk](https://meigen-ai.github.io/InfiniteTalk/) — `08.2025` — `open-source` `research`
Infinite-length talking-head video generation driven by TTS.
#### [Mistral Voxtral](https://mistral.ai/news/voxtral-tts) — `07.2025` — `online`
Mistral's 4B-parameter TTS with superior emotional expressiveness across 9 languages and ultra-low time-to-first-audio latency.
#### [VoxCPM](https://openbmb.github.io/VoxCPM-demopage/) — `06.2025` — `open-source` `research`
End-to-end context-aware TTS model (from OpenBMB, makers of MiniCPM) that infers tone/emotion/prosody directly from text and performs zero-shot voice cloning from short audio samples.
#### [Kani TTS](https://www.nineninesix.ai/n/kani-tts) — `06.2025` — `online`
Super low-latency TTS model.
#### [Spark TTS](https://github.com/sparkaudio/spark-tts) — `03.2025` — `open-source` `local` `free`
LLM-based TTS built on Qwen2.5; high-quality bilingual (EN/ZH) voice cloning without separate acoustic models.
#### [Sesame AI](https://www.sesame.com/research/crossing_the_uncanny_valley_of_voice#demo) — `03.2025` — `online`
State-of-the-art voice synthesis; crosses the uncanny valley of voice realism.
#### [GPT-4o Mini TTS](https://openai.fm/) — `03.2025` — `online` `freemium`
OpenAI's compact TTS offering, accessible via openai.fm.
#### [FastRTC](https://github.com/gradio-app/fastrtc) — `02.2025` — `open-source` `free`
Real-time communication library for building voice AI agents in Python.
#### [Kokoro-82M](https://huggingface.co/hexgrad/Kokoro-82M) — `01.2025` — `open-source` `local` `free`
Lightweight open-source TTS model (82M parameters).
#### [Synthesia](https://www.synthesia.io/) — `online` `paid`
Generate a video of yourself speaking in 100+ languages from a single recording.

### Speech-to-Text & Transcription
#### [MAI-Transcribe 2.5](https://microsoft.ai/news/mai-transcribe-2-5/) — `12.2026` — `online` `api` `paid`
Microsoft's speech recognition update: an hour of audio in under 6 seconds for $0.10, 65 languages with auto-detection, keyword biasing for up to 10,000 terms, and 23% lower word error rate than MAI-Transcribe-2; on Foundry, OpenRouter and Vercel AI Gateway. *(supersedes MAI-Transcribe-2)*
#### [Gemini Transcribe 1](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-transcribe-1/) — `12.2026` — `online` `api`
Google's speech-to-text model for recordings up to 8 hours in 93 languages, with word timestamps, up to 8 speakers and 1,000 custom terms, plus a streaming Transcribe Live 1 version. *(supersedes Gemini 3.5 Transcribe)*
#### [Inworld Voice Isolator](https://github.com/inworld-ai/voice-isolator) — `11.2026` — `open-source` `local` `free`
Inworld's Apache-2.0 speech denoiser that strips background noise, music and other voices at 48 kHz, as an offline model plus a streaming one with 63 ms of algorithmic latency; runs on CUDA, Apple silicon or CPU.
#### [Whistle](https://cactuscompute.com/blog/whistle) — `10.2026` — `open-source` `local` `free`
Cactus Compute's 16.9MB single-file speech-to-text model for phones, wearables, and microcontrollers — CPU-only, 7 languages, word-level timestamps, 11ms to first token; 8.6x smaller than Whisper Base while beating it on LibriSpeech. Shares Needle 3's runtime, so audio can feed tool calls directly.
#### [Underdog Bark 3.0](https://underdog.ai/bark) — `10.2026` — `open-source` `local` `free`
Conway Research's on-device speech-to-text model built from NVIDIA Parakeet (CC-BY 4.0); the smallest variant is a 163 MB download and it reportedly matches Parakeet and Whisper Large.
#### [NVIDIA Nemotron 3.5 Transcribe](https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B) — `10.2026` — `open-source` `local` `free`
NVIDIA's open-weight (OpenMDW-1.1) 30B-A4B offline speech model for up to one hour of audio in 40 languages, with speaker attribution, word timestamps, speech translation and audio Q&A.
#### [Phonon-2](https://github.com/fermionresearch/phonon) — `09.2026` — `open-source` `local` `free`
Fermion Research's 164MB English speech-to-text model — Parakeet TDT 0.6B v3 quantized to ~2.1 bits/weight while matching its 2.5GB teacher (5.21% average WER, below Whisper large-v3-turbo); transcribes an hour of audio in ~20s on a MacBook Air.
#### [Confucius4-R2T2](https://github.com/netease-youdao/Confucius4-R2T2) — `09.2026` — `open-source` `local` `free`
NetEase Youdao's lightweight 1.7B streaming ASR model — true real-time recognition (not just fast batch transcription) with configurable 80ms–2s chunks and accuracy close to offline ASR; light enough for local deployment.
#### [CrisperWhisper](https://nyra-labs.com/crisperwhisper) — `07.2026` — `online` `api`
Verbatim/controllable multilingual speech-to-text supporting 99+ languages with ~30ms word-level timestamp accuracy, offering both verbatim and cleaned transcription modes.
#### [Mega-ASR](https://xzf-thu.github.io/Mega-ASR/) — `05.2026` — `open-source` `research`
Speech recognition model built for noisy environments — maintains accuracy where standard ASR fails.
#### [GPT-Realtime-Whisper](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) — `05.2026` — `online` `api`
OpenAI's streaming speech-to-text model — transcribes speech live as the speaker talks.
#### [Cohere Transcribe](https://cohere.com/blog/transcribe) — `03.2026` — `open-source` `free`
Open-source speech recognition model from Cohere.
#### [Voxtral Transcribe 2](https://mistral.ai/news/voxtral-transcribe-2) — `02.2026`
Mistral's second-generation speech-to-text transcription model.
#### [VibeVoice ASR](https://huggingface.co/microsoft/VibeVoice-Realtime-0.5B) — `02.2026` — `open-source` `free`
Microsoft's audio-to-text speech recognition model.
#### [NovaSR](https://github.com/ysharma3501/NovaSR) — `02.2026` — `open-source` `free`
Tiny model for audio upscaling and enhancement.
#### [NVIDIA PersonaPlex](https://huggingface.co/nvidia/personaplex-7b-v1) — `02.2026` — `online`
Natural conversational AI with customizable roles and voices.
#### [NVIDIA Parakeet TDT](https://venturebeat.com/ai/nvidia-launches-fully-open-source-transcription-ai-model-parakeet-tdt-0-6b-v2-on-hugging-face/) — `04.2024` — `open-source` `local` `free`
NVIDIA's fully open-source transcription model — transcribes 60 minutes of audio in under 1 second.

### Translation
#### [Gemini 4 Live / Gemini 4 Live Translate](https://blog.google/innovation-and-ai/models-and-research/gemini-models/gemini-4-live-gemini-4-live-translate/) — `12.2026` — `online` `api`
Google's real-time voice models: Gemini 4 Live answers in 0.39 s (3× faster than Gemini 3.8 Live), can react on its own to what it sees through the camera and offers 2,000+ preset voices, while Gemini 4 Live Translate covers 70+ languages with under 2 s start latency; in the Gemini app, Google Translate, Meet, AI Studio and the Live API. *(supersedes Gemini 3.5 Live Translate)*
#### [Hy-MT3](https://github.com/Tencent-Hunyuan/Hy-MT3) — `11.2026` — `open-source` `local`
Tencent Hunyuan's open translation models for 102 languages (1.8B, 7B and 30B-A3B, plus FP8 and GGUF builds), with control over tone, style and terminology and tuning for video game localization. *(supersedes Hunyuan MT (HY-MT) and HY-MT 1.5)*
#### [Hy-SimulMT](https://github.com/Tencent-Hunyuan/Hy-SimulMT) — `10.2026` — `open-source` `local`
Tencent Hunyuan's real-time simultaneous Chinese↔English speech translation (30B-A3B) that outputs translated text and speech, with optional real-time voice cloning.
#### [Qwen3.8-LiveTranslate](https://qwen.ai/blog?id=qwen3.8-livetranslate) — `09.2026` — `online`
Alibaba's next-gen real-time simultaneous interpretation model — Hybrid-MoE Thinker-Talker architecture cuts average lag (LAAL) from 2.8s to 2.3s across 60 languages, preserving speaker timbre and handling multi-speaker diarization. *(supersedes Qwen3.5 LiveTranslate)*
#### [GPT-Realtime-Translate](https://openai.com/index/advancing-voice-intelligence-with-new-models-in-the-api/) — `05.2026` — `online` `api`
OpenAI's live speech translation model — translates from 70+ input languages into 13 output languages in real time at speaking pace.
#### [Just-Dub-It](https://justdubit.github.io/) — `05.2026` — `open-source` `research`
Dubs videos into other languages while preserving speaker identity and lip synchronization — audio-visual diffusion adapted with LoRA; presented at SIGGRAPH 2026.
#### [TinyAya](https://huggingface.co/CohereForAI/tiny-aya) — `03.2026` — `open-source`
Small multimodal translation model.
#### [Higgs Audio v2](https://www.boson.ai/blog/higgs-audio-v2) — `07.2025` — `online`
Real-time speech-to-speech translation — speak in one language, be heard in another.

> **Removed (superseded):** ElevenLabs v1/v2/v3 (v4 exists) · IndexTTS2 (2.5 exists) · MAI-Transcribe-1 (2 exists) · Qwen3.5 LiveTranslate (3.8 exists) · Audio8-TTS-Preview-0.1b (Audio8-TTS-Realistic-Air exists) · Zonos (ZONOS3-Mini exists) · Hunyuan MT (HY-MT) (Hy-MT3 exists) · HY-MT 1.5 (Hy-MT3 exists) · MAI-Transcribe-2 (MAI-Transcribe 2.5 exists) · Gemini 3.5 Live Translate (Gemini 4 Live / Gemini 4 Live Translate exists) · Google Gemini TTS (Gemini 3.8 Flash TTS exists) · GPT-Live (GPT-Live-1.2 exists) · Gemini 3.5 Transcribe (Gemini Transcribe 1 exists)
> **Moved:** Seaweed 7B → `video-generation.md` *(video generation model, not audio)*
