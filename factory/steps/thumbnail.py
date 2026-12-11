"""Шаг 9. Обложка 1280x720: картинка (Nano Banana, с референсом главного героя) + текст Pillow."""
import textwrap

from PIL import Image, ImageDraw

from ..context import read_json
from ..providers import _font, generate_image
from .characters import ref_path


def run(ctx):
    out = ctx.path("final", "thumbnail.jpg")
    if out.exists():
        ctx.log("Обложка уже есть — пропуск")
        return
    seo = read_json(ctx.dir / "final" / "seo.json", {}) or {}
    chars = ctx.script().get("characters", [])
    refs = [ref_path(ctx, chars[0]["id"])] if chars and ref_path(ctx, chars[0]["id"]).exists() else None
    base = ctx.path("final", "thumb_base.png")
    if not base.exists():
        ctx.log("Генерирую фон обложки")
        generate_image(ctx, f"{ctx.style().get('visual_style', '')}. YouTube thumbnail, no text, "
                            f"{seo.get('thumbnail_prompt', '')}", base, refs=refs, aspect="16:9")
    img = Image.open(base).convert("RGB")
    img = img.resize((1280, int(img.height * 1280 / img.width)))
    if img.height < 720:
        img = img.resize((int(img.width * 720 / img.height), 720))
    img = img.crop((0, 0, 1280, 720))
    text = (seo.get("thumbnail_text") or "").upper()
    if text:
        d = ImageDraw.Draw(img)
        font = _font(110)
        lines = textwrap.wrap(text, 14)[:3]
        y = 720 - 40 - len(lines) * 120
        for line in lines:
            d.text((50, y), line, font=font, fill="#FFE600", stroke_width=8, stroke_fill="black")
            y += 120
    img.save(out, "JPEG", quality=90)
    ctx.log("Обложка готова")
