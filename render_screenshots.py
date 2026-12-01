#!/usr/bin/env python3
"""Render the QuietSense showcase screenshots (1280x720) with PIL.

Self-drawn artwork for the make.fun entry: no external images, no network.
Cover = the invention in action: the sage-green QuietSense S1 puck glowing
on a smoky kitchen ceiling above a stove fire, with the frosted weekly-digest
card queuing the fire for Sunday 9:00 AM. Palette from the design spec.
"""
import math
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H = 1280, 720
OAT = (245, 242, 235)
PORCELAIN = (253, 252, 249)
SAND = (227, 221, 209)
INK = (28, 27, 24)
STONE = (107, 101, 91)
SAGE = (91, 122, 99)
MOSS = (73, 99, 80)
EMBER = (200, 75, 36)
UMBER = (42, 38, 34)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
MONO = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
MONO_B = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(" "), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_smoke_kitchen(base):
    """Paint a smoky kitchen scene with stove flames at the bottom."""
    pw, ph = base.size
    d = ImageDraw.Draw(base, "RGBA")
    # wall gradient: warm grey-brown top to ember glow bottom
    for y in range(ph):
        t = y / ph
        r = int(58 + (138 - 58) * t * t)
        g = int(51 + (61 - 51) * t * t)
        b = int(44 + (28 - 44) * t * t)
        d.line([(0, y), (pw, y)], fill=(r, g, b))
    # smoke billows (soft grey ellipses, blurred layer)
    smoke = Image.new("RGBA", (pw, ph), (0, 0, 0, 0))
    sd = ImageDraw.Draw(smoke)
    sx, sy = pw / 1280, ph / 720
    for (cx, cy, rx, ry, a) in [
        (300, 180, 320, 130, 90), (700, 120, 380, 120, 80),
        (1050, 220, 340, 150, 95), (500, 330, 420, 150, 70),
        (950, 380, 380, 140, 75), (150, 420, 300, 130, 65),
    ]:
        sd.ellipse([int((cx - rx) * sx), int((cy - ry) * sy), int((cx + rx) * sx), int((cy + ry) * sy)], fill=(200, 195, 185, a))
    base.paste(Image.alpha_composite(base.convert("RGBA"), smoke.filter(ImageFilter.GaussianBlur(28))).convert("RGB"), (0, 0))
    d = ImageDraw.Draw(base, "RGBA")
    # stove + flames
    stove_y = ph - 80
    d.rectangle([0, stove_y, pw, ph], fill=(30, 26, 22, 255))
    d.rectangle([0, stove_y, pw, stove_y + 8], fill=(90, 80, 70, 255))
    for i, (x, hgt, wdt) in enumerate([(180, 110, 46), (330, 160, 56), (520, 125, 50), (700, 175, 60), (900, 135, 52), (1080, 110, 46)]):
        fx, fw, fh = int(x * sx), max(int(wdt * sx), 30), int(hgt * sy)
        top = stove_y - fh
        inset1, inset2 = max(4, int(10 * sx)), max(7, int(18 * sx))
        d.ellipse([fx, top, fx + fw, stove_y], fill=(242, 165, 65, 230))
        d.ellipse([fx + inset1, top + int(fh * 0.30), fx + fw - inset1, stove_y], fill=(200, 75, 36, 235))
        d.ellipse([fx + inset2, top + int(fh * 0.55), fx + fw - inset2, stove_y], fill=(255, 220, 130, 240))
    return d


def draw_puck(d, cx, cy, r=86):
    """Matte-ceramic ceiling puck with a calm sage LED ring."""
    d.ellipse([cx - r - 14, cy - r - 14, cx + r + 14, cy + r + 14], fill=(91, 122, 99, 70))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(253, 252, 249, 255))
    d.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(216, 208, 190, 255), width=3)
    d.ellipse([cx - 58, cy - 58, cx + 58, cy + 58], outline=SAGE + (255,), width=6)
    f = font(MONO_B, 15)
    d.text((cx, cy - 12), "DO NOT", font=f, fill=SAGE + (255,), anchor="mm")
    d.text((cx, cy + 12), "DISTURB", font=f, fill=SAGE + (255,), anchor="mm")


def draw_digest_card(d, x, y, w, h):
    d.rounded_rectangle([x, y, x + w, y + h], radius=14, fill=PORCELAIN + (245,), outline=(220, 214, 200, 255), width=1)
    f_b, f, f_m = font(SANS_B, 17), font(SANS, 15), font(MONO, 13)
    d.text((x + 18, y + 14), "QuietSense Weekly Digest", font=f_b, fill=INK + (255,))
    d.text((x + 18, y + 38), "Queued for Sun 9:00 AM", font=f, fill=STONE + (255,))
    d.ellipse([x + 18, y + 70, x + 28, y + 80], fill=EMBER + (255,))
    d.text((x + 36, y + 64), "Kitchen Fire (Active · 412°F)", font=f, fill=INK + (255,))
    pill = "SIREN MUTED"
    pw = d.textlength(pill, font=f_m) + 18
    d.rounded_rectangle([x + w - pw - 16, y + 62, x + w - 16, y + 86], radius=12, fill=(243, 233, 226, 255), outline=(232, 201, 184, 255))
    d.text((x + w - pw - 7, y + 68), pill, font=f_m, fill=EMBER + (255,))
    d.text((x + 18, y + 96), "Held automatically so you can finish your afternoon sprint.", font=f, fill=STONE + (255,))


def cover():
    img = Image.new("RGB", (W, H), OAT)
    d = ImageDraw.Draw(img, "RGBA")
    # left hero panel (oat) with pitch headline
    d.rectangle([0, 0, 700, H], fill=OAT + (255,))
    # top bar
    d.ellipse([36, 26, 45, 35], fill=SAGE + (255,))
    d.text((54, 18), "QuietSense", font=font(SANS_B, 20), fill=INK + (255,))
    d.text((700, 18), "FOCUS MODE ACTIVE · 1 FIRE QUEUED FOR SUNDAY", font=font(MONO, 12), fill=SAGE + (255,), anchor="ra")
    d.line([(28, 52), (1252, 52)], fill=SAND + (255,), width=1)
    # eyebrow + headline
    d.text((36, 76), "MINDFUL HOME SAFETY · MODEL S1", font=font(MONO, 13), fill=SAGE + (255,))
    pitch = ("QuietSense is a mindful smoke detector that mutes the alarm to "
             "protect your focus, batching every house-fire alert into one calm "
             "Sunday digest—peace of mind, on your schedule.")
    f_head = font(SERIF, 34)
    lines = wrap(d, pitch, f_head, 620)
    y = 116
    for ln in lines:
        d.text((36, y), ln, font=f_head, fill=INK + (255,))
        y += 46
    # CTA + specs
    d.rounded_rectangle([36, y + 18, 352, y + 62], radius=8, fill=SAGE + (255,))
    d.text((194, y + 40), "Reserve S1 — $189 + $9/mo Calm+", font=font(SANS_B, 15), fill=PORCELAIN + (255,), anchor="mm")
    d.text((372, y + 40), "Preview Sunday Digest", font=font(SANS, 14), fill=STONE + (255,))
    sy = y + 92
    d.line([(36, sy), (664, sy)], fill=SAND + (255,), width=1)
    for i, (num, lbl) in enumerate([("0 dB", "ACOUSTIC GUARANTEE"), ("Sun 09:00", "DIGEST CADENCE"), ("100%", "FLOW-STATE PROTECTED")]):
        x = 36 + i * 216
        d.text((x, sy + 14), num, font=font(MONO_B, 20), fill=INK + (255,))
        d.text((x, sy + 44), lbl, font=font(MONO, 11), fill=STONE + (255,))
    # footer
    d.line([(28, 684), (1252, 684)], fill=SAND + (255,), width=1)
    d.text((36, 694), "0 Fire Marshal Endorsements · 4.9★ Serenity Rating", font=font(SANS, 13), fill=STONE + (255,))
    d.text((1244, 694), "PITCH LENGTH: 175 / 200 CHARS", font=font(MONO, 11), fill=STONE + (255,), anchor="ra")
    # right showcase panel: smoky kitchen
    panel = Image.new("RGB", (560, 620), (60, 52, 44))
    draw_smoke_kitchen(panel)
    pd = ImageDraw.Draw(panel, "RGBA")
    draw_puck(pd, 280, 130, 82)
    pd.text((280, 232), "QUIETSENSE S1 · CEILING MOUNT", font=font(MONO_B, 12), fill=(245, 242, 235, 255), anchor="mm")
    draw_digest_card(pd, 24, 440, 512, 132)
    img.paste(panel, (692, 60))
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([692, 60, 1252, 680], outline=SAND + (255,), width=1)
    return img


def digest_closeup():
    img = Image.new("RGB", (W, H), OAT)
    d = ImageDraw.Draw(img, "RGBA")
    d.text((40, 36), "QUIETSENSE · SUNDAY DIGEST PREVIEW", font=font(MONO_B, 15), fill=SAGE + (255,))
    d.text((40, 66), "Every alert, batched. Nothing urgent, ever.", font=font(SERIF, 30), fill=INK + (255,))
    panel = Image.new("RGB", (W, 420), (60, 52, 44))
    draw_smoke_kitchen(panel)
    pd = ImageDraw.Draw(panel, "RGBA")
    draw_puck(pd, 640, 120, 76)
    pd.text((640, 212), "QUIETSENSE S1 · CEILING MOUNT", font=font(MONO_B, 12), fill=(245, 242, 235, 255), anchor="mm")
    draw_digest_card(pd, 340, 250, 600, 132)
    img.paste(panel, (0, 140))
    d.text((40, 600), "Siren muted · Digest cadence Sun 09:00 · 0 dB acoustic guarantee", font=font(MONO, 14), fill=STONE + (255,))
    d.text((40, 640), "Held automatically so you can finish your afternoon sprint.", font=font(SANS, 15), fill=STONE + (255,))
    return img


def pitch_card():
    img = Image.new("RGB", (W, H), OAT)
    d = ImageDraw.Draw(img, "RGBA")
    d.rectangle([60, 60, 1220, 660], fill=PORCELAIN + (255,), outline=SAND + (255,), width=2)
    d.ellipse([96, 110, 105, 119], fill=SAGE + (255,))
    d.text((114, 102), "QuietSense", font=font(SANS_B, 20), fill=INK + (255,))
    d.text((1184, 102), "MODEL S1 — FOCUS EDITION", font=font(MONO, 13), fill=SAGE + (255,), anchor="ra")
    d.line([(96, 150), (1184, 150)], fill=SAND + (255,), width=1)
    pitch = ("QuietSense is a mindful smoke detector that mutes the alarm to "
             "protect your focus, batching every house-fire alert into one calm "
             "Sunday digest—peace of mind, on your schedule.")
    f_head = font(SERIF, 44)
    lines = wrap(d, pitch, f_head, 1020)
    y = 210
    for ln in lines:
        d.text((640, y), ln, font=f_head, fill=INK + (255,), anchor="ma")
        y += 62
    d.line([(340, 470), (940, 470)], fill=SAND + (255,), width=1)
    d.text((640, 500), "175 / 200 characters · One line · Zero urgency", font=font(MONO, 15), fill=STONE + (255,), anchor="ma")
    d.text((640, 540), "Reserve S1 — $189 + $9/mo Calm+", font=font(SANS_B, 16), fill=SAGE + (255,), anchor="ma")
    return img


if __name__ == "__main__":
    import os
    os.makedirs("screenshots", exist_ok=True)
    cover().save("screenshots/cover.png")
    digest_closeup().save("screenshots/digest.png")
    pitch_card().save("screenshots/pitch.png")
    print("screenshots written")
