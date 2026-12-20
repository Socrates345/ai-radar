# Image Generation

> Personal selection of the best image generation models and tools at their respective release dates. Sorted newest first.

### Image Generation
#### [FLUX 3.1 Image](https://bfl.ai/blog/flux-3-1) — `12.2026` — `online` `api` `paid`
Black Forest Labs' image model update with mask-based editing, multi-reference consistency and in-image text editing, 1 MP in about 3 s and output up to 16 MP (4K), in fast ($0.015) and quality ($0.03) modes per 1 MP image through Image Studio and the API. *(supersedes FLUX 3 Image)*
#### [Ideogram 4.6 Dev](https://github.com/ideogram-oss/ideogram4.6) — `12.2026` — `open-source` `local` `free`
Ideogram's 9.3B open-weight image generator and editor, with edits that leave the rest of the picture untouched, multiple reference images and ComfyUI workflows; weights are gated and free for non-commercial use or under $1M revenue. *(supersedes Ideogram 4.0)*
#### [Nano Banana 3](https://blog.google/innovation-and-ai/models-and-research/gemini-models/nano-banana-3/) — `12.2026` — `online` `api` `freemium`
Google's image model that lets you select, move, resize or recolour single objects in a picture, with layered SVG output, transparent backgrounds, native 2K and upscaling to 4K/8K; in the Gemini app, Flow, AI Studio and the API. *(supersedes Nano Banana 2)*
#### [Midjourney V9](https://www.midjourney.com/updates/version-9) — `12.2026` — `online` `paid`
Midjourney's new default model, with longer prompts, readable text, a Thinking mode for complex requests, live previews while you type and a 4K upscaler.
#### [Muse Image 2](https://research.meta.ai/blog/muse-video2-and-image2) — `12.2026` — `online` `api`
Meta's image generation and editing model with reference-image input, in the Muse app and through the API at $0.01 per image. *(supersedes Muse Image)*
#### [MiniMax H3-Image](https://huggingface.co/MiniMaxAI/MiniMax-H3-Image) — `11.2026` — `open-source` `api`
MiniMax's 33.1B open-weights image model from the H3 family, with generation and editing in one checkpoint, native ~16 MP output (up to 4096×4096), 6 sampling steps and up to 16 reference images; MiniMax community license, ~69 GB at BF16.
#### [ChatGPT Images 2.6 / GPT-Image-2.6](https://openai.com/index/introducing-images-2-6/) — `11.2026` — `online` `api` `paid`
OpenAI's image engine update, which adds animated GIF generation and editing, SVG export and image markup for precise edits, with ~50% faster generation; the API ships Flare (speed) and Sunburst (quality). *(supersedes ChatGPT Images 2.5 / GPT-Image-2.5)*
#### [Seedream 5.5](https://seed.bytedance.com/en/blog/more-realistic-images-more-stable-editing-across-100-rounds-introducing-seedream-5-5) — `11.2026` — `online` `api`
ByteDance Seed's image model update, with untouched regions kept stable across up to 100 editing rounds, native RGBA/transparent output and better small-text rendering; on Dreamina, CapCut and BytePlus. *(supersedes Seedream 5.0)*
#### [Microsoft MAI Image 2.7](https://microsoft.ai/news/introducing-mai-image-2-7/) — `11.2026` — `online` `api`
Microsoft AI's image generation and editing model, with a cheaper Flash tier, fine-grained edits that stay consistent across rounds and transparent-background output; #1 on Artificial Analysis image editing at launch, about $35 per 1,000 images (Flash ~$10) on Foundry, fal and OpenRouter. *(supersedes Microsoft MAI-Image-2.5)*
#### [Kling Image 4.0](https://kling.ai/blog/kling-image-4-stunningly-realistic-sharp-precise) — `11.2026` — `online` `api`
Kuaishou's image model with native 8K output, up to 2,000 characters of in-image text with 70+ preset fonts, and a series mode that makes up to 10 coordinated images from one prompt; in Kling Creative Studio and via API.
#### [Ming-Image-0.2-Design](https://huggingface.co/inclusionAI/Ming-Image-0.2-Design) — `11.2026` — `open-source` `free`
inclusionAI's 6B MIT-licensed text-to-image model for design work (UI drafts, e-commerce hero images, layouts) with better composition, lighting and text rendering, #1 among open-weight models on Artificial Analysis at release; validated on an 80 GB GPU at 2048×2048. *(supersedes Ming-Image-0.1-Design)*
#### [FLUX 3 Image Klein](https://huggingface.co/collections/black-forest-labs/flux-3-image-klein) — `10.2026` — `open-source` `local`
Black Forest Labs' 5.6B open-weights semantic image editor and generator, with natural-language editing, bounding-box placement and up to 4K output, on a single consumer GPU. *(supersedes FLUX.2 Klein)*
#### [MOSS-Image](https://github.com/OpenMOSS/MOSS-Image) — `10.2026` — `open-source` `local` `free`
OpenMOSS's 5B Apache-2.0 text-to-image model, strong at anime and game scenes and lightly filtered, with Comfy-Org ComfyUI packaging and a quantized variant that runs in about 4 GB of VRAM.
#### [Qwen-Image-2.1](https://github.com/QwenLM/Qwen-Image-2.1) — `09.2026` — `open-source` `local` `free`
Alibaba's 7B open-weight unified image generation/editing model — native transparency (RGBA), up to 10-reference-image editing, 2K output; runs locally on consumer hardware. Research license only, not for commercial use.
#### [Reve 2.1](https://reve.art/) — `07.2026` — `online`
Reve's "image as code" layout-first model — reasons about layout/hierarchy before rendering, native 4K, strong in-image text rendering; ranked #2 on Text-to-Image Arena behind GPT-Image-2. *(supersedes reve.art/2.0)*
#### [Qwen Image 3](https://qwen.ai/blog?id=qwen-image-3.0) — `07.2026` — `api` `online` `paid`
Alibaba Qwen's third-generation image model accepting up to 4,500-token prompts for single-pass generation of complex layouts, dense infographics, and legible small text across 12 languages.
#### [PixelDiT](https://huggingface.co/Comfy-Org/PixelDiT/tree/main) — `06.2026` — `open-source` `local` `free`
Pixel-space diffusion model for high-resolution (4K) image generation/upscaling, distributed as ComfyUI checkpoints.
#### [Krea 2](https://www.krea.ai/krea-2-open-source) — `05.2026` — `open-source` `local` `free`
Krea's first foundation image model built from scratch (12.9B-param DiT); ships as Krea 2 Raw (undistilled, for fine-tuning) and Krea 2 Turbo (8-step distilled, ~2s for 2K images).
#### [Z-Image](https://github.com/Tongyi-MAI/Z-Image) — `04.2026` — `open-source` `local` `free`
Alibaba/Tongyi-MAI's open-source image generation initiative; best local model at 02.2026 release. Includes Z-Image-Turbo and Z-Image-Edit variants.
#### [Qwen Image 2](https://arxiv.org/abs/2605.10730) — `01.2026` — `open-source`
Alibaba's omni-capable foundation model unifying high-fidelity text-to-image generation and precise image editing.
#### [Ovis Image](https://github.com/AIDC-AI/Ovis-Image) — `12.2025` — `open-source` `local` `free`
Specialized in calligraphy and text-rich image generation.
#### [PosterCopilot](https://postercopilot.github.io) — `12.2025`
AI-driven poster and layout generation.
#### [Pomelli](https://labs.google/pomelli/about/) — `12.2025` — `online` `free`
Google's brand and design system generator — full visual identity from a prompt.
#### [NanoBanana Pro](https://blog.google/innovation-and-ai/technology/ai/nano-banana-2/) — `11.2025` — `online` `api` `freemium`
Google's Gemini-3-Pro-based image generation/editing model — cinematic quality and strong graphic-design output; predecessor to Nano Banana 2.
#### [Lumina-DiMOO](https://synbol.github.io/Lumina-DiMOO/) — `10.2025` — `open-source` `research`
Versatile image generation model with strong general-purpose performance.
#### [Qwen-Image](https://huggingface.co/spaces/Qwen/Qwen-Image) — `08.2025` — `open-source` `online` `free`
Qwen's multimodal image generation model; best-in-class as of August 2025.
#### [OmniGen 2](https://vectorspacelab.github.io/OmniGen2/) — `06.2025` — `open-source` `research`
Unified multimodal generator following complex fine-grained instructions, with decoupled architecture and built-in self-correction.
#### [Imagen 4](https://deepmind.google/technologies/imagen/) — `05.2025` — `online` `paid`
Google DeepMind's image generation model; top-tier at release.
#### [Higgsfield Soul](https://higgsfield.ai/) — `04.2025` — `online`
Specialized in generating realistic human portraits and faces.
#### [FLUX 1.1 Pro Ultra](https://replicate.com/black-forest-labs/flux-1.1-pro-ultra) — `11.2024` — `api` `paid`
Black Forest Labs' highest-quality FLUX API variant.
#### [FLUX.1 KREA dev](https://krea.ai/) — `11.2024` — `online` `free`
High-quality FLUX fine-tune available for free through KREA AI.
#### [Recraft v3](https://replicate.com/recraft-ai/recraft-v3) — `11.2024` — `online` `paid`
Top-performing image generation model in benchmarks; especially strong for design and vector work.
#### [Leonardo.ai](https://app.leonardo.ai/) — `online` `freemium` `platform`
Full-featured image generation platform supporting FLUX and other leading models.

### Research & Demos
#### [Iris-3B](https://github.com/speridlabs/iris-3b) — `10.2026` — `open-source` `research`
Speridlabs' 3B-parameter pixel-space image generator that doubles as a general vision learner, aimed at replacing DINOv2-style backbones on dense tasks; code and weights on GitHub/Hugging Face.
#### [DanceOPD](https://danceopd.github.io/) — `06.2026` — `open-source` `research`
ByteDance research unifying text-to-image generation and editing into one distilled flow-matching model, treating each source capability as a velocity field.
#### [RealGen](https://yejy53.github.io/RealGen) — `12.2025` — `open-source` `research`
High-realism image generation model.
#### [Voost](https://nxnai.github.io/Voost/) — `08.2025` — `online`
AI-powered clothes swapper from a reference image.
#### [X-Portrait 2](https://github.com/ByteAIGC/X-Portrait2) — `06.2025` — `open-source` `research`
ByteDance's expressive portrait animation and neural motion reenactment pipeline.
#### [NiT](https://wzdthu.github.io/NiT/) — `06.2025` — `open-source` `research`
Image generation supporting any aspect ratio without quality loss.
#### [OmniSVG](https://omnisvg.github.io/) — `04.2025` — `open-source` `research`
End-to-end multimodal SVG generation built on pre-trained vision-language models — AI-native vector output.
#### [UNO](https://bytedance.github.io/UNO/) — `04.2025` — `open-source` `research`
ByteDance's image generation model for people and clothing with strong subject consistency.
#### [BizGen](https://github.com/1230young/bizgen) — `03.2025` — `open-source` `research`
Microsoft Research framework for article-level infographic generation with layout-guided cross-attention.
#### [MV-Adapter](https://huanngzh.github.io/MV-Adapter-Page/) — `12.2024` — `open-source` `research`
Multi-view consistent image generation from a single reference image.
#### [FLOAT](https://deepbrainai-research.github.io/float/) — `12.2024` — `open-source` `research`
Face animation from a single image using flow-based motion generation.
#### [Google Whisk](https://labs.google/fx/tools/whisk) — `12.2024` — `online` `free`
Google's experimental tool: use images as prompts instead of text for image generation.
#### [FLUX Playground](https://playground.bfl.ai/) — `online` `freemium` `platform`
Official Black Forest Labs web playground for FLUX image generation and editing.

### AI Image Detection
#### [UniGenDet](https://ivg-yanranzhang.github.io/UniGenDet/) — `05.2025` — `open-source` `research`
Universal detector for AI-generated images — identifies synthetic content across multiple generation methods.

> **Entries moved to other files:** MagicQuill, DyPE (ComfyUI node), Higgsfield Steal, Facepoke → `image-editing-design.md` · arena.ai → `general-tools.md` *(image model comparison arena)*
> **Incoming from other files:** Nano Banana 2, NanoBanana Pro → from `video-generation.md`/`image-editing-design.md` *(both are image models, not video/upscaling)*
> **Removed (superseded):** Seedream 3.0, Seedream 4.0 (5.0 exists) · Imagen 3 (4 exists) · FLUX 1.0 · GPT-4o images early note / ChatGPT Images 2.0 (2.5 exists) · Ideogram (Ideogram 4.0 exists) · reve.art/2.0 (2.1 exists) · FLUX.2 Klein (FLUX 3 Image Klein exists) · ChatGPT Images 2.5 / GPT-Image-2.5 (ChatGPT Images 2.6 / GPT-Image-2.6 exists) · Seedream 5.0 (Seedream 5.5 exists) · Microsoft MAI-Image-2.5 (MAI Image 2.7 exists) · Ming-Image-0.1-Design (Ming-Image-0.2-Design exists) · FLUX 3 Image (FLUX 3.1 Image exists) · Ideogram 4.0 (Ideogram 4.6 Dev exists) · Nano Banana 2 (Nano Banana 3 exists) · Muse Image (Muse Image 2 exists)
