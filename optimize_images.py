import os
from PIL import Image

SRC_DIR = "E:/Codex/2026-07-29-17-12-13/miao-heritage-app/assets"
OUT_DIR = SRC_DIR

# source basename -> semantic jpg name
MAPPING = {
    "Portrait_of_a_Miao_ethnic_mino_2026-07-30T01-53-42.png": "hero.jpg",
    "Traditional_Chinese_Miao_ethni_2026-07-30T01-54-47.png": "batik.jpg",
    "Close_up_detail_of_exquisite_t_2026-07-30T01-49-37.png": "embroidery-feature.jpg",
    "Traditional_Miao_split_thread__2026-07-30T01-52-05.png": "card-fine.jpg",
    "Traditional_Miao_seed_stitch_e_2026-07-30T01-51-18.png": "card-dots.jpg",
    "Traditional_Miao_piled_embroid_2026-07-30T01-51-19.png": "card-relief.jpg",
    "Traditional_Miao_braid_embroid_2026-07-30T01-51-18.png": "card-braid.jpg",
    "Traditional_Chinese_Miao_ethni_2026-07-30T01-51-18.png": "tl-antique.jpg",
    "Mid_century_Chinese_Miao_silve_2026-07-30T01-52-04.png": "tl-forge.jpg",
    "1980s_1990s_Chinese_Miao_silve_2026-07-30T01-52-04.png": "tl-market.jpg",
    "Contemporary_Chinese_Miao_silv_2026-07-30T01-52-04.png": "tl-runway.jpg",
    "Mystical_Chinese_Miao_ethnic_B_2026-07-30T01-52-04.png": "story-butterfly.jpg",
    "Epic_Chinese_Miao_ethnic_Great_2026-07-30T01-52-04.png": "story-migration.jpg",
    "Chinese_Miao_ethnic_Sisters__M_2026-07-30T01-52-41.png": "story-sisters.jpg",
    "High_fashion_runway_model_wear_2026-07-30T01-52-41.png": "cross-runway.jpg",
    "Contemporary_art_gallery_exhib_2026-07-30T01-52-40.png": "cross-gallery.jpg",
    "Sustainable_luxury_fashion_bra_2026-07-30T01-52-40.png": "cross-studio.jpg",
}

MAX_DIM = 1400
QUALITY = 82

total_in = 0
total_out = 0
for src, dst in MAPPING.items():
    sp = os.path.join(SRC_DIR, src)
    dp = os.path.join(OUT_DIR, dst)
    if not os.path.exists(sp):
        print(f"MISSING: {src}")
        continue
    with Image.open(sp) as im:
        im = im.convert("RGB")
        w, h = im.size
        scale = min(1.0, MAX_DIM / max(w, h))
        if scale < 1.0:
            im = im.resize((int(w * scale), int(h * scale)), Image.LANCZOS)
        im.save(dp, "JPEG", quality=QUALITY, optimize=True, progressive=True)
    sin = os.path.getsize(sp) / 1024
    sout = os.path.getsize(dp) / 1024
    total_in += sin
    total_out += sout
    print(f"{dst:24s} {im.size[0]}x{im.size[1]}  {sin:7.0f}KB -> {sout:6.0f}KB")

print(f"\nTOTAL  {total_in/1024:.1f}MB -> {total_out/1024:.1f}MB")
