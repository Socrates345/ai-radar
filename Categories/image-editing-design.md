# Image Editing & Design

> Personal selection of the best image editing tools, design platforms, and visual AI utilities. Sorted newest first within each section.

### Image Editing
#### [Ideogram 4.6](https://ideogram.ai/models/4.6/) — `11.2026` — `online` `api`
Ideogram's multi-turn image editing and generation model, now with native 4K output (not upscaled), up to five reference images and masked Precise Edit, ranked #1 on Rapidata's multi-step image edit benchmark; app and API only, while the open-weight text-to-image model remains Ideogram 4.0 in `image-generation.md`. *(supersedes Ideogram 4.5)*
#### [Bria RMBG 3.0](https://huggingface.co/briaai/RMBG-3.0) — `11.2026` — `open-source` `local`
Bria's third-generation background remover, an 8B model built on Fibo 2.0 that outputs a soft alpha matte in 4 diffusion steps; gated weights under CC BY-NC 4.0 (non-commercial), needing roughly 32 GB+ of GPU memory.
#### [BEN3](https://github.com/PramaLLC/BEN3) — `11.2026` — `open-source` `local` `free`
BackgroundErase's image and video background remover: the MIT-licensed open model (DINOv3 ViT-B/16 encoder, three candidate masks at 1024×1024) handles hair strands, soft edges and several subjects, while the stronger fusion-network version stays behind their web app and API.
#### [AnyStitch](https://github.com/cecret3350/AnyStitch) — `11.2026` — `open-source` `research`
SIGGRAPH Asia 2026 panorama stitcher that places overlapping photos taken from different positions in a shared 3D space (Depth Anything 3) and fills gaps and seams with a FLUX.2-klein-9B LoRA, e.g. 23 photos into a 100+ MP panorama; Apache-2.0 code, LoRA checkpoints and the AnyStitchSyn dataset are released.
#### [Krea 3](https://www.krea.ai/blog/introducing-krea-3) — `10.2026` — `online` `api` `paid`
Krea's natural-language image-editing model that changes only the requested elements, with most edits in under 8 seconds at native 2K ($0.06 per image); closed, unlike the open Krea 2 in `image-generation.md`.
#### [Fibo 2.0](https://huggingface.co/briaai/Fibo-2.0-dev) — `10.2026` — `open-source` `local`
BRIA's 8B open image editor and generator (non-distilled dev base for fine-tuning) with multi-reference editing of up to four images; CC BY-NC 4.0, non-commercial only.
#### [AlphaAnything](https://github.com/WLuLi/AlphaAnything) — `10.2026` — `open-source` `research`
LoRA and alpha-branch adapters that make pretrained generators (FLUX.2, Qwen-Image, Qwen-Image-Edit) output RGBA directly, either generating transparent images from text or splitting an existing image into separate transparent layers, including glass, thin fabric and hair; paper arXiv 2610.32413.
#### [Lucida](https://github.com/egeorcun/lucida) — `07.2026` — `open-source` `local` `free`
BiRefNet fine-tune for background removal that preserves glass, camouflage, text, glow, and line art where general-purpose removers fail.
#### [ReDesign](https://github.com/jintae-00/ReDesign) — `06.2026` — `open-source` `research`
Agentic system that reverse-engineers a flat raster image back into an editable design — text with typography, vector shapes, images, groups, z-order.
#### [Ideogram Object Remover](https://ideogram.ai/tools/object-remover/) — `online` `platform`
Upload an image, brush over an unwanted object, and it's erased with natural background fill.
#### [ControlLight](https://yfyang007.github.io/ControlLight/) — `05.2026` — `open-source` `research`
Controllable low-light image enhancement with a new dataset (Light100K) enabling fine-grained, linear light control.
#### [EditCrafter](https://editcrafter.github.io/) — `04.2026` — `open-source` `research`
High-quality AI image editing with precise instruction following.
#### [ZenCtrl](https://fotographer.ai/zenctrl) — `03.2026` — `online`
Add realistic backgrounds to transparent or isolated objects/images.
#### [RealRestorer](https://yfyang007.github.io/RealRestorer/) — `03.2026` — `open-source` `research`
Repairs and restores damaged or degraded images.
#### [Statics2Dynamics](https://liangbingzhao.github.io/statics2dynamics/) — `02.2026` — `open-source` `research`
Physics-aware image editor that adds realistic motion and dynamics to static images.
#### [Krea AI](https://www.krea.ai/) — `02.2026` — `online` `freemium`
Powerful real-time AI image editing — see edits applied live as you prompt.
#### [InfCam](https://emjay73.github.io/InfCam/) — `12.2025` — `open-source` `research`
Change and animate camera movements within a still image.
#### [ReCo](https://zhw-zhang.github.io/ReCo-page/) — `12.2025` — `open-source` `research`
Region-constraint in-context generation for instruction-based image/video editing.
#### [Generative Refocusing](https://generative-refocusing.github.io/) — `12.2025` — `open-source` `research`
Refocus an image to a different depth of field after the fact.
#### [DyPE](https://github.com/wildminder/ComfyUI-DyPE) — `12.2025` — `open-source` `local` `free`
ComfyUI node for artifact-free 4K+ image generation with FLUX.
#### [ChronoEdit](https://research.nvidia.com/labs/toronto-ai/chronoedit/) — `10.2025` — `open-source` `research`
NVIDIA research image editor; considered best-in-class at time of discovery.
#### [GRAG Image Editing](https://little-misfit.github.io/GRAG-Image-Editing/) — `10.2025` — `open-source` `research`
Applies edits with a gradient blend — partial rather than absolute changes for subtle, natural results.
#### [RefVTON](https://github.com/360CVGroup/RefVTON) — `10.2025` — `open-source` `research`
State-of-the-art virtual try-on — swap clothing on a person in an image.
#### [Inpaint4Drag](https://visual-ai.github.io/inpaint4drag/) — `09.2025` — `open-source` `research`
Edit images by dragging elements to new positions with AI-powered inpainting.
#### [FLUX Kontext dev](https://bfl.ai/announcements/flux-1-kontext-dev) — `07.2025` — `open-source` `local` `free`
FLUX model with native image editing: input image + text prompt for precise contextual edits.
#### [JarvisArt](https://jarvisart.vercel.app/) — `07.2025` — `online`
AI photo editor.
#### [XVerse](https://bytedance.github.io/XVerse/) — `06.2025` — `open-source` `research`
ByteDance's framework for editing images containing multiple consistent characters.
#### [Higgsfield Steal](https://higgsfield.ai/) — `06.2025` — `online`
Chrome extension to recreate any web image from scratch using it as a visual reference.
#### [Chain-of-Zoom](https://bryanswkim.github.io/chain-of-zoom/) — `05.2025` — `open-source` `research`
Progressive super-resolution zoom — generates coherent fine detail at increasing magnification.
#### [Calligrapher](https://calligrapher2025.github.io/Calligrapher/) — `05.2025` — `open-source` `research`
Edit and replace text within images while preserving style and context.
#### [HiFi-Inpaint](https://correr-zhou.github.io/HiFi-Inpaint/) — `05.2025` — `open-source` `research`
Detail-preserving human and product image generation — ideal for advertising visuals.
#### [Reflection Removal](https://huggingface.co/spaces/huawei-bayerlab/windowseat-reflection-removal-web) — `05.2025` — `open-source` `online` `free`
Remove mirror and glass reflections from photos (Huawei Bay Labs).
#### [Vec2Pix](https://guolanqing.github.io/Vec2Pix/) — `05.2025` — `open-source` `research`
Image editing via vector identification — select and modify image regions using vector primitives.
#### [DreamO](https://github.com/bytedance/DreamO) — `04.2025` — `open-source` `research`
ByteDance's reference-based image generation: create new images consistent with a reference character.
#### [TokenLight](https://vrroom.github.io/tokenlight/) — `04.2025` — `open-source` `research`
Precise light source control for image editing and relighting.
#### [PixelHacker](https://hustvl.github.io/PixelHacker/) — `04.2025` — `open-source` `research`
Remove unwanted objects from images with context-aware inpainting.
#### [TheRASR](https://therasr.github.io/) — `04.2025` — `open-source` `research`
Deblur and anti-aliasing tool for sharpening image details.
#### [Bokeh Diffusion](https://atfortes.github.io/projects/bokeh-diffusion/) — `03.2025` — `open-source` `research`
Apply professional background blur (bokeh) to any image.
#### [Tight Inversion](https://tight-inversion.github.io/) — `02.2025` — `open-source` `research`
Image editing via improved inversion for better edit-faithfulness.
#### [Gemini 2.0](https://gemini.google.com/) — `12.2024` — `online` `freemium`
Google's multimodal model; best-in-class for both creating and editing images at release.
#### [MagicQuill](https://magicquill.art/) — `11.2024` — `open-source` `research`
Interactive AI drawing tool with stroke-by-stroke AI assistance and inpainting.
#### [Facepoke](https://huggingface.co/spaces/hacksider/FacePoke) — `10.2024` — `open-source` `online` `free`
Interactive face expression and pose editing directly in the browser.
#### [DeepAI Image Editor](https://deepai.org/machine-learning-model/image-editor) — `online` `freemium`
Versatile AI-powered image editing tool.

### Image Upscaling
#### [Kandinsky Image SR 2.0](https://github.com/kandinskylab/kandinsky-image-sr) — `11.2026` — `open-source` `local` `free`
Kandinsky Lab's MIT-licensed single-transformer image enhancer: ×1 clean-up at native resolution or ×2/×4 upscaling (e.g. 2K to 8K) with an adjustable creativity setting, released in BF16 and GGUF Q8_0.
#### [Magnific](https://magnific.ai/) — `12.2023` — `online` `paid`
Best AI image upscaler for documentary accuracy and preserving original photo integrity.

### Design & UI Tools
#### [Unlimited SVG](https://github.com/baidu/Unlimited-SVG) — `12.2026` — `open-source` `local` `free`
Baidu's MIT-licensed image-to-SVG model (mixture-of-experts, ~0.5B active parameters) that turns even complex images into fully editable vector graphics, with weights on Hugging Face and vLLM inference.
#### [Claude Design](https://claude.ai) — `04.2026` — `online` `paid`
Claude's native design generation capabilities — UI, brand, and visual design from prompts.
#### [QuiverAI](https://quiver.ai/) — `05.2025` — `online`
Frontier AI-first design tool.
#### [GlyphPrinter](https://henghuiding.com/GlyphPrinter/) — `05.2025` — `open-source` `research`
High-quality typography and typographic layout generation.
#### [VecGlypher](https://xk-huang.github.io/VecGlypher/) — `04.2025` — `open-source` `research`
AI-generated vector glyphs and custom text fonts.
#### [Ideogram Vector](https://ideogram.ai/models/vector/) — `online` `api` `paid`
Ideogram's text- or image-to-SVG model for logos, prints and illustrations, with shape-by-shape editing and recoloring; $0.10–0.32 per SVG via app or API.
#### [Canva AI](https://www.canva.com/) — `online` `freemium` `platform`
Canva's suite of AI-powered design features including magic layers and generative fill.
#### [Adobe Photoshop / Firefly](https://www.adobe.com/products/photoshop.html) — `online` `paid` `platform`
Industry-standard editing software with deep AI/Firefly integration for generation and editing.
#### [Playground](https://playground.com/) — `online` `freemium` `platform`
AI-assisted design platform for creating graphics and compositions.
#### [Galileo AI](https://www.usegalileo.ai/) — `online` `paid`
AI-native UI and product design generation from text prompts.

> **Entries moved to other files:** PartCrafter → `3d-tools.md` *(image to 3D mesh)* · DaVinci Resolve AI → `video-editing.md` *(video software)* · Sana (NVIDIA) → `image-generation.md` *(4K image gen)* · v0, replicate, fal.ai → `general-tools.md` · NanoBanana Pro → `image-generation.md` *(full gen/edit model, not primarily an upscaler; date corrected 06.2025 → 11.2025)*
> **Removed (superseded):** Ideogram 4.5 (Ideogram 4.6 exists)
