# Music & Audio Generation

> Personal selection of the best music generation, audio synthesis, and video-to-audio tools. Sorted newest first within each section.

### Music Generation
#### [ACE Music V1 Flash](https://github.com/ACE-Music/ACE-Music-V1-Flash) — `12.2026` — `open-source` `local` `free`
Open ~2B text-to-song model that writes an editable score (ABC notation) before the audio, then streams songs of up to 10 minutes at 48 kHz in 30 languages; Apache-2.0 code, weights under their own community license, from 8 GB of VRAM.
#### [Magenta RealTime 3](https://github.com/magenta/magenta-realtime) — `12.2026` — `open-source` `local` `free`
Google's 2.3B open model that listens to you sing or play and generates a matching accompaniment live, with style prompts and control over drums, bass and other parts; Apache-2.0 code, CC BY 4.0 weights. *(supersedes Magenta Realtime 2)*
#### [Lyria 4](https://blog.google/innovation-and-ai/models-and-research/google-labs/introducing-lyria-4/) — `12.2026` — `online`
Google's music model for tracks up to 5 minutes that can also regenerate one section, swap single stems and translate lyrics while keeping the melody; in Flow Music, the Gemini app and AI Studio. *(supersedes Lyria 3)*
#### [MiniMax Music 3.0](https://www.minimax.io/blog/minimax-music-3-0-next-generation-open-weights-production-ready-versatile-music-model) — `08.2026` — `open-source` `local` `online` `api` `free`
MiniMax's open-weight music model — composes, arranges, and produces complete songs up to 5 minutes from a concept + optional lyrics, pairing an 8B LLM with a flow-matching synthesis stack. *(supersedes Minimax Music 2.5)*
#### [HappyShrimp](https://www.happyshrimp.ai/) — `08.2026` — `online` `free`
Alibaba's AI song generator (beta) — text-prompt-to-full-song generation (melody, arrangement, lyrics, vocals), or instrumental/custom-lyrics mode; a sibling product to the already-catalogued HappyHorse, not the same tool.
#### [MiDashengLM-Gen](https://xingws.github.io/midashenglm-gen-demo/) — `08.2026` — `research`
Generates unified audio scenes — speech, music, sound effects, and environmental audio simultaneously from text, with emotion control across nine languages.
#### [Mirelo Audio-to-MIDI](https://mirelo.ai/blog/turning-audio-to-midi) — `07.2026` — `open-source` `free` `online`
Transcribes a full music mix into separate, instrument-labeled MIDI tracks, plus detects chords/key/tempo, with one-click DAW export.
#### [Khala](https://khala-music-ai.github.io/Khala-demo/) — `05.2026` — `open-source` `free`
High-fidelity open-source full-song generation from text descriptions and lyrics — developed at the Central Conservatory of Music; top open-source music model at release.
#### [Stable Audio 3](https://stability.ai/news-updates/meet-stable-audio-3-the-model-family-built-for-artistic-experimentation-with-open-weight-models) — `05.2026` — `open-source` `local` `free`
Stability AI's open-weight audio family for SFX and music generation — built for artistic experimentation with full local use.
#### [ACE-Step 1.5](https://github.com/ace-step/ACE-Step-1.5) — `04.2026` — `open-source` `local` `free`
Best open-source music generation model at release.
#### [HeartMula](https://github.com/HeartMuLa/heartlib) — `02.2026` — `open-source` `free`
Open-source music foundation model.
#### [SongBloom](https://cypress-yang.github.io/SongBloom_demo/) — `06.2025` — `open-source` `research`
Coherent full-song generation with consistent structure and musical logic.
#### [ACE-Step](https://ace-step.github.io/) — `06.2025` — `open-source` `local` `free`
Offline open-source music generation; predecessor to ACE-Step 1.5.
#### [Foundation-1](https://github.com/RoyalCities/RC-stable-audio-tools) — `05.2025` — `open-source` `local` `free`
Free open-source model for music production; fast, low VRAM.
#### [Adobe Firefly Audio](https://www.adobe.com/products/firefly/features/sound-effect-generator.html) — `05.2025` — `online` `paid` `platform`
Adobe Firefly's sound effects generation — strong for cinematic SFX.
#### [Stable Audio 2.5](https://stability.ai/news/stability-ai-and-arm-release-stable-audio-open-small-enabling-real-world-deployment-for-on-device-audio-control) — `04.2025` — `online` `paid`
Stability AI's enterprise audio model for professional sound production; also has a small on-device variant.
#### [Mureka O1](https://mureka.ai) — `03.2025` — `online`
Chain-of-thought AI music model — applies reasoning to music composition.
#### [InspireMusic](https://funaudiollm.github.io/inspiremusic/) — `02.2025` — `open-source` `research`
Open music/song/audio generation toolkit from Alibaba's FunAudioLLM lab, combining audio tokenizers with an autoregressive transformer and flow-matching model for long-form (up to ~8 min) text-to-music.
#### [ElevenLabs SFX](https://elevenlabs.io/) — `01.2025` — `online` `freemium`
ElevenLabs' sound effects generation models (v2).
#### [YuE](https://github.com/multimodal-art-projection/YuE) — `01.2025` — `open-source` `local` `free`
Open-source AI music generation model.
#### [Suno v6](https://suno.com/) — `09.2026` — `online` `freemium`
Suno's first licensed model family (partnered with Warner Music, BMG, Believe) — ships as v6 (flagship, Pro), v6-wild (more varied/experimental, Pro), and v6-mini (faster, free tier). *(supersedes Suno v4)*
#### [Udio](https://www.udio.com/) — `04.2024` — `online` `freemium`
AI music generation platform; pivoted to a fully licensed model in late 2025 after label settlements (UMG, WMG).
#### [Riffusion](https://www.riffusion.com/) — `12.2022` — `online` `free`
Music generation via spectrogram diffusion; strong for experimental and ambient styles.

### AI Singing
#### [VocalRender](https://pymaster17.github.io/VocalRender/) — `07.2026` — `research`
Score-native singing voice synthesis — converts composer inputs (lyrics, MIDI pitch, note values, tempo) directly into expressive singing audio without phoneme-level alignment.
#### [SoulX Singer](https://soul-ailab.github.io/soulx-singer/) — `02.2026` — `open-source` `research`
Open-source AI singing voice generation model.
#### [DiffRhythm](https://github.com/ASLP-lab/DiffRhythm) — `03.2025` — `open-source` `research`
Diffusion-based rhythm and singing generation.

### Video / Image to Audio
#### [DeFormer](https://huggingface.co/facebook/deformer) — `12.2026` — `local` `free` `research`
Meta FAIR's music source separator that splits a stereo mix into 12 instrument stems in a single pass instead of the usual four, with several checkpoint sizes (largest 155.8M parameters); weights are CC BY-NC 4.0, non-commercial.
#### [Seed Audio 1.5](https://seed.bytedance.com/en/seedaudio1_5) — `11.2026` — `online` `api`
ByteDance Seed's audio model that generates dialogue, music and sound effects from text, audio or a silent video, dubs speech into 30+ languages while keeping the voice, splits output into separate voice, SFX and ambience tracks, and generates up to 6 minutes at once; on Dreamina/Jimeng, CapCut and the Volcano Engine API, no open weights.
#### [WavFlow](https://facebookresearch.github.io/WavFlow/) — `05.2026` — `open-source` `research`
Meta's video-to-audio generation model — synthesizes synchronized sound effects and ambient audio conditioned on video content.
#### [Meta SAM Audio](https://github.com/facebookresearch/sam-audio) — `12.2025` — `open-source` `research`
Meta's audio editing model — segment and manipulate audio tracks.
#### [PrismaAudio](https://prismaudio-project.github.io/) — `11.2025` — `open-source` `research`
Generate synchronized audio from video input.
#### [ThinkSound](https://thinksound-project.github.io/) — `06.2025` — `open-source` `research`
Generate audio that is semantically grounded in video content.
#### [VisAudio](https://kszpxxzmc.github.io/VisAudio-project) — `04.2025` — `open-source` `research`
Generate AI audio synchronized to video.
#### [AudioX](https://zeyuet.github.io/AudioX/) — `03.2025` — `open-source` `research`
Generate audio from any input modality — video, image, text, or a combination.
#### [LavaSR](https://github.com/ysharma3501/LavaSR) — `02.2025` — `open-source` `research`
Low-quality audio augmentation and super-resolution.
#### [ACE Music v1](https://acemusic.ai/acemusic-v1/) — `online` `freemium`
ACE Studio's song generator from text or lyrics with per-section performance instructions, MIDI export and stem splitting; #1 on Artificial Analysis's vocal-music leaderboard (1160 Elo, ahead of Suno v6); an open ACE Music v1 Flash is planned for late 2026.

> **Removed (superseded):** Suno v1/v2/v3/v4 (v6 exists) · ACE-Step (1.5 exists — kept as reference for offline use) · Magenta Realtime 2 (Magenta RealTime 3 exists) · Lyria 3 (Lyria 4 exists)
