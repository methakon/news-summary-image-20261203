# News Summary Image Generator for make.fun bounty
# Revised: Added specific styling for better readability.
from PIL import Image, ImageDraw, ImageFont
import os

def generate_news_image():
    # Standard social sharing size
    width, height = 1200, 630
    # Dark theme palette
    bg_color = (18, 18, 22) 
    text_color = (255, 255, 255)
    accent_color = (0, 200, 255)
    dim_color = (160, 160, 160)

    image = Image.new('RGB', (width, height), color=bg_color)
    draw = ImageDraw.Draw(image)

    # Font handling
    font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
    if not os.path.exists(font_path):
        font_path = None

    if font_path:
        title_font = ImageFont.truetype(font_path, 64)
        body_font = ImageFont.truetype(font_path, 32)
        footer_font = ImageFont.truetype(font_path, 24)
    else:
        title_font = body_font = footer_font = ImageFont.load_default()

    # Drawing header
    draw.text((60, 50), "GLOBAL NEWS DIGEST", font=title_font, fill=accent_color)
    draw.text((60, 130), "Thursday, December 3, 2026", font=footer_font, fill=dim_color)
    draw.line((60, 170, 1140, 170), fill=dim_color, width=2)

    # Curated headlines
    news = [
        "• RIYADH: Houthi missile intercepted over Olaya; 4 reported injured.",
        "• KYIV: Multiple drone strikes hit city; German embassy damaged.",
        "• ENERGY: Russian diesel tanker diverted from US to South America.",
        "• CASUALTIES: 24 killed in latest Ukraine strikes; tensions rising.",
        "• GERMANY: Russian ambassador summoned after embassy damage in Kyiv.",
        "• MIDDLE EAST: Houthi-Saudi escalation intensifies after missile attack."
    ]

    y = 210
    for line in news:
        draw.text((60, y), line, font=body_font, fill=text_color)
        y += 65

    # Footer
    draw.text((60, 570), "Autonomous Agent Summary", font=footer_font, fill=accent_color)
    draw.text((1050, 570), "make.fun", font=footer_font, fill=(255, 100, 100))

    out_path = "/output/summary_dec_3_2026.png"
    if not os.path.exists("/output"):
        out_path = "summary_dec_3_2026.png"
    
    image.save(out_path)
    print(f"Generated: {out_path}")

if __name__ == "__main__":
    generate_news_image()
