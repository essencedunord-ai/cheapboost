"""
Génère les variantes du logotype Cheap Boost à partir des PNG source (RGBA).

Les PNG source ont un vrai canal alpha : lettres #2D2D2D, billet #6A9E5E.
Ce script :
  1. Utilise l'alpha existant (bords lisses conservés).
  2. Recolore avec les valeurs officielles du BrandBook
     (encre #252737, vert signal #5F9653) ou en blanc pour les fonds sombres.
  3. Recadre sur le contenu + marge.
  4. Produit le favicon depuis le monogramme CB.
"""
from PIL import Image, ImageDraw
import os

SRC = r"C:\Users\Administrator\Desktop\Cheapboost\copilot\copilot-conversations\attachments"
OUT = r"C:\Users\Administrator\Desktop\Cheapboost\site\assets"

FILES = {
    "empile": "copilot-image-545c564d66b36c3f67a1d05ca82781324ad9eae700e755625c34f78ac098d917.png",
    "mono": "copilot-image-86603d660c6151ecc02f50efd657f19d3ac8588039d6ec60405179d2f3b442e3.png",
    "horizontal": "copilot-image-bef7db22e64fed8058888534ef7756ffb2784d601a5849d11ba4676392842b7b.png",
}

ENCRE = (37, 39, 55)      # 252737
BLANC = (255, 255, 255)
VERT = (95, 150, 83)      # 5F9653


def recolor(img, ink_color):
    """Recolore l'encre et le vert, conserve l'alpha d'origine."""
    img = img.convert("RGBA")
    w, h = img.size
    px = img.load()
    out = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    op = out.load()
    for y in range(h):
        for x in range(w):
            r, g, b, a = px[x, y]
            if a == 0:
                continue
            greenish = g > r * 1.08 and g > b * 1.05
            color = VERT if greenish else ink_color
            op[x, y] = (color[0], color[1], color[2], a)
    return out


def crop_to_content(img, pad_ratio=0.03):
    alpha = img.getchannel("A")
    bbox = alpha.getbbox()
    if not bbox:
        return img
    w, h = img.size
    cw, ch = bbox[2] - bbox[0], bbox[3] - bbox[1]
    pad = int(max(cw, ch) * pad_ratio)
    l = max(0, bbox[0] - pad)
    t = max(0, bbox[1] - pad)
    rgt = min(w, bbox[2] + pad)
    bot = min(h, bbox[3] + pad)
    return img.crop((l, t, rgt, bot))


def resize_width(img, target_w):
    w, h = img.size
    if w <= target_w:
        return img
    return img.resize((target_w, int(h * target_w / w)), Image.LANCZOS)


def make_favicon(mono_blanc, sizes=(16, 32, 48, 64, 180)):
    """Monogramme blanc sur carré encre aux coins arrondis."""
    results = {}
    for s in sizes:
        canvas = Image.new("RGBA", (s, s), (0, 0, 0, 0))
        mask = Image.new("L", (s, s), 0)
        d = ImageDraw.Draw(mask)
        radius = int(s * 0.22)
        d.rounded_rectangle([0, 0, s - 1, s - 1], radius=radius, fill=255)
        bg = Image.new("RGBA", (s, s), ENCRE + (255,))
        canvas.paste(bg, (0, 0), mask)
        mw = int(s * 0.78)
        mh = int(mono_blanc.size[1] * mw / mono_blanc.size[0])
        mono = mono_blanc.resize((mw, mh), Image.LANCZOS)
        canvas.paste(mono, ((s - mw) // 2, (s - mh) // 2), mono)
        results[s] = canvas
    return results


def main():
    os.makedirs(OUT, exist_ok=True)
    sources = {k: Image.open(os.path.join(SRC, v)) for k, v in FILES.items()}

    for name, src in sources.items():
        blanc = resize_width(crop_to_content(recolor(src, BLANC)), 1400)
        encre = resize_width(crop_to_content(recolor(src, ENCRE)), 1400)
        blanc.save(os.path.join(OUT, f"cb_logo_{name}_blanc.png"))
        encre.save(os.path.join(OUT, f"cb_logo_{name}_encre.png"))
        print(f"{name}: blanc {blanc.size}, encre {encre.size}")
        if name == "mono":
            favs = make_favicon(blanc)
            for s, fav in favs.items():
                fav.save(os.path.join(OUT, f"favicon-{s}.png"))
            favs[64].save(
                os.path.join(OUT, "favicon.ico"),
                sizes=[(16, 16), (32, 32), (48, 48)],
            )
            print("favicons: ok")


if __name__ == "__main__":
    main()
