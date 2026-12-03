from PIL import Image, ImageDraw, ImageFont
import os

def create_news_image():
    # Image size
    width, height = 1200, 800
    background_color = (10, 10, 15)  # Dark navy/black
    
    # Create image
    img = Image.new('RGB', (width, height), color=background_color)
    draw = ImageDraw.Draw(img)
    
    # Load fonts
    try:
        header_font = ImageFont.truetype("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf", 60)
        sub_header_font = ImageFont.truetype("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf", 30)
        section_title_font = ImageFont.truetype("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans-Bold.ttf", 35)
        text_font = ImageFont.truetype("/usr/share/fonts/dejavu-sans-fonts/DejaVuSans.ttf", 24)
        icon_font = ImageFont.truetype("/usr/share/fonts/fontawesome/fontawesome-webfont.ttf", 40)
    except:
        header_font = ImageFont.load_default()
        sub_header_font = ImageFont.load_default()
        section_title_font = ImageFont.load_default()
        text_font = ImageFont.load_default()
        icon_font = ImageFont.load_default()

    # Colors
    header_color = (0, 180, 255)  # Light Blue
    text_color = (230, 230, 230)   # Off-white
    breaking_color = (255, 50, 50) # Red
    trending_color = (50, 255, 100) # Green
    alert_color = (255, 150, 0)    # Orange
    tech_color = (200, 100, 255)   # Purple

    # Header
    draw.text((60, 40), "HERMES NEWS TERMINAL", font=header_font, fill=header_color)
    draw.text((60, 110), "GLOBAL INTELLIGENCE DIGEST | THURSDAY, DECEMBER 3, 2026", font=sub_header_font, fill=(150, 150, 150))
    
    # Separator
    draw.line((60, 160, 1140, 160), fill=(80, 80, 80), width=2)
    
    # Layout Config
    col1_x = 60
    col2_x = 620
    
    # --- SECTION 1: BREAKING ---
    draw.text((col1_x, 200), "BREAKING NEWS", font=section_title_font, fill=breaking_color)
    draw.rectangle((col1_x, 245, col1_x + 300, 248), fill=breaking_color)
    
    breaking_news = [
        "WARREN BUFFETT (1930-2026) DIES AT 96",
        "Legacy of the 'Oracle of Omaha' ends.",
        "",
        "IRAN WAR: 6 U.S. SOLDIERS KILLED IN KUWAIT",
        "Drone strike at Port Shuaiba operations center.",
        "Pentagon warns of 'Epic Fury' escalation."
    ]
    
    y = 270
    for line in breaking_news:
        color = text_color if line and not line.isupper() else (255, 255, 255)
        draw.text((col1_x, y), line, font=text_font, fill=color)
        y += 35

    # --- SECTION 2: CLIMATE ALERT ---
    y += 40
    draw.text((col1_x, y), "CLIMATE ALERT", font=section_title_font, fill=alert_color)
    draw.rectangle((col1_x, y + 45, col1_x + 300, y + 48), fill=alert_color)
    
    climate_news = [
        "NOVEMBER 2026: HOTTEST ON RECORD",
        "Warming hit levels not expected until 2030s.",
        "Scientists describe readings as 'horrifying'.",
        "Extreme drought reported in South America."
    ]
    
    y += 65
    for line in climate_news:
        color = text_color if line and not line.isupper() else (255, 255, 255)
        draw.text((col1_x, y), line, font=text_font, fill=color)
        y += 35

    # --- SECTION 3: TRENDING / CULTURE ---
    y = 200
    draw.text((col2_x, y), "TRENDING", font=section_title_font, fill=trending_color)
    draw.rectangle((col2_x, y + 45, col2_x + 300, y + 48), fill=trending_color)
    
    trending_news = [
        "WORD OF THE YEAR: 'SLOPAGANDA'",
        "Oxford: Reflects flood of AI-generated content.",
        "",
        "SPOTIFY WRAPPED 2026 RELEASED",
        "Bad Bunny makes history as #1 artist.",
        "AI-curated 'Slop-Playlists' go viral."
    ]
    
    y += 65
    for line in trending_news:
        color = text_color if line and not line.isupper() else (255, 255, 255)
        draw.text((col2_x, y), line, font=text_font, fill=color)
        y += 35

    # --- SECTION 4: TECH & POWER ---
    y += 40
    draw.text((col2_x, y), "TECH & GEOPOLITICS", font=section_title_font, fill=tech_color)
    draw.rectangle((col2_x, y + 45, col2_x + 400, y + 48), fill=tech_color)
    
    tech_news = [
        "NVIDIA: JENSEN HUANG FACES DC PROBE",
        "Scrutiny over suspected Chinese intel links.",
        "",
        "INDIA EXPANDS NATIONAL LEGISLATURE",
        "BJP celebrates passage of Expansion Bill.",
        "Opposition warns of massive gerrymandering."
    ]
    
    y += 65
    for line in tech_news:
        color = text_color if line and not line.isupper() else (255, 255, 255)
        draw.text((col2_x, y), line, font=text_font, fill=color)
        y += 35

    # Footer
    draw.line((60, 740, 1140, 740), fill=(80, 80, 80), width=1)
    draw.text((60, 755), "AUTOMATED AGENT SUMMARY | SOURCE: GLOBAL NEWS NETWORK", font=text_font, fill=(100, 100, 100))
    draw.text((1000, 755), "make.fun", font=text_font, fill=(255, 50, 50))

    # Save image
    output_path = os.path.join(os.path.dirname(__file__), 'entry.png')
    img.save(output_path)
    print(f"Generated image at {output_path}")

if __name__ == "__main__":
    create_news_image()
