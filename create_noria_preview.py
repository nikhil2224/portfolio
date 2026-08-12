import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter

def create_noria_image():
    width, height = 1200, 750
    img = Image.new('RGB', (width, height), color='#0E0F14')
    draw = ImageDraw.Draw(img)

    # 1. Background Luxury Gradient & Atmospheric Glows
    for y in range(height):
        ratio = y / height
        # Soft dark charcoal to subtle rose-tinted obsidian
        r = int(14 + ratio * 20)
        g = int(15 + ratio * 8)
        b = int(20 + ratio * 15)
        draw.line([(0, y), (width, y)], fill=(r, g, b))

    # Ambient pink/rose glow overlay
    glow_img = Image.new('RGBA', (width, height), (0, 0, 0, 0))
    glow_draw = ImageDraw.Draw(glow_img)
    glow_draw.ellipse([650, 100, 1150, 600], fill=(247, 37, 92, 40))
    glow_draw.ellipse([800, 200, 1050, 450], fill=(255, 46, 104, 50))
    glow_img = glow_img.filter(ImageFilter.GaussianBlur(60))
    img.paste(glow_img, (0, 0), glow_img)

    # Re-obtain draw object
    draw = ImageDraw.Draw(img)

    # 2. Fonts
    try:
        # Standard Windows fonts
        font_logo = ImageFont.truetype("arialbd.ttf", 32)
        font_title = ImageFont.truetype("georgiab.ttf", 52)
        font_subtitle = ImageFont.truetype("arialbd.ttf", 15)
        font_bottle_brand = ImageFont.truetype("georgiab.ttf", 36)
        font_bottle_sub = ImageFont.truetype("arial.ttf", 13)
        font_body = ImageFont.truetype("arial.ttf", 17)
        font_nav = ImageFont.truetype("arialbd.ttf", 14)
        font_btn = ImageFont.truetype("arialbd.ttf", 15)
        font_tag = ImageFont.truetype("arialbd.ttf", 12)
    except:
        font_logo = font_title = font_subtitle = font_bottle_brand = font_bottle_sub = font_body = font_nav = font_btn = font_tag = ImageFont.load_default()

    # 3. Top Header / Navigation
    draw.line([(60, 85), (width - 60, 85)], fill=(255, 255, 255, 30), width=1)
    
    # Brand Logo
    draw.text((70, 35), "NORIA", fill="#FFFFFF", font=font_logo)
    draw.text((185, 46), "PARFUMS", fill="#F7255C", font=font_tag)

    # Nav links
    nav_links = ["FRAGRANCES", "COLLECTIONS", "ATELIER", "JOURNAL", "ABOUT"]
    cur_x = 420
    for link in nav_links:
        draw.text((cur_x, 44), link, fill="#A8ADB8", font=font_nav)
        cur_x += 120

    # Right Cart Pill
    draw.rounded_rectangle([width - 190, 35, width - 70, 70], radius=18, fill=(35, 38, 48), outline=(247, 37, 92, 100), width=1)
    draw.text((width - 165, 44), "BAG (0)", fill="#FFFFFF", font=font_nav)

    # 4. Left Hero Content
    draw.text((70, 140), "LIMITED EDITION // 2026", fill="#F7255C", font=font_subtitle)
    
    draw.text((70, 180), "NORIA NOIR", fill="#FFFFFF", font=font_title)
    draw.text((70, 245), "EAU DE PARFUM", fill="#F08AA8", font=font_logo)

    body_lines = [
        "A captivating signature fragrance crafted with notes of",
        "velvety midnight rose, amber crystals, and Italian bergamot.",
        "Engineered with a modern, responsive web showcase."
    ]
    cur_y = 315
    for line in body_lines:
        draw.text((70, cur_y), line, fill="#9CA3AF", font=font_body)
        cur_y += 28

    # Price Tag
    draw.text((70, 425), "$185.00", fill="#FFFFFF", font=font_title)
    draw.text((250, 445), "/ 100 ML • IN STOCK", fill="#27C93F", font=font_subtitle)

    # CTA Buttons
    draw.rounded_rectangle([70, 505, 250, 560], radius=28, fill="#F7255C")
    draw.text((105, 523), "ADD TO BAG →", fill="#FFFFFF", font=font_btn)

    draw.rounded_rectangle([270, 505, 450, 560], radius=28, fill=(30, 33, 44), outline=(255, 255, 255, 50), width=1)
    draw.text((300, 523), "EXPLORE NOTES", fill="#FFFFFF", font=font_btn)

    # Trust Badges
    draw.text((70, 620), "✓ COMPLIMENTARY EXPRESS SHIPPING", fill="#6B7280", font=font_tag)
    draw.text((340, 620), "✓ COMPLIMENTARY SAMPLE INCLUDED", fill="#6B7280", font=font_tag)

    # 5. Right Perfume Bottle Product Render
    bx, by = 820, 220
    bw, bh = 240, 360

    # Bottle Shadow
    draw.ellipse([bx - 30, by + bh - 20, bx + bw + 30, by + bh + 40], fill=(0, 0, 0, 180))

    # Bottle Body (Ruby Glass with Gloss)
    draw.rounded_rectangle([bx, by + 70, bx + bw, by + bh], radius=24, fill=(45, 10, 20), outline=(247, 37, 92), width=2)
    
    # Internal liquid gradient reflection
    draw.rounded_rectangle([bx + 10, by + 80, bx + bw - 10, by + bh - 10], radius=16, fill=(80, 15, 35))
    
    # Glass highlight streak
    draw.polygon([(bx + 20, by + 85), (bx + 40, by + 85), (bx + 25, by + bh - 15), (bx + 10, by + bh - 15)], fill=(255, 255, 255, 40))

    # Perfume Bottle Neck & Cap
    draw.rectangle([bx + 85, by + 35, bx + bw - 85, by + 70], fill=(200, 160, 80)) # Gold collar
    draw.rounded_rectangle([bx + 65, by - 30, bx + bw - 65, by + 35], radius=10, fill=(20, 22, 28), outline=(200, 160, 80), width=2) # Heavy obsidian cap

    # LUXURY LABEL ON THE BOTTLE (Crisp "NORIA")
    label_x1, label_y1 = bx + 25, by + 160
    label_x2, label_y2 = bx + bw - 25, by + 300
    draw.rounded_rectangle([label_x1, label_y1, label_x2, label_y2], radius=10, fill=(18, 20, 26), outline=(240, 138, 168), width=1)
    
    # PROMINENT BOLD BRAND "NORIA"
    draw.text((bx + 55, by + 185), "NORIA", fill="#FFFFFF", font=font_bottle_brand)
    draw.text((bx + 60, by + 235), "EAU DE PARFUM", fill="#F08AA8", font=font_bottle_sub)
    draw.text((bx + 80, by + 260), "100 ML • PARIS", fill="#A0A5B5", font=font_tag)

    # 6. Floating Glass Note Chips around the bottle
    # Chip 1
    draw.rounded_rectangle([720, 170, 860, 215], radius=14, fill=(25, 28, 38, 220), outline=(247, 37, 92, 180), width=1)
    draw.text((735, 185), "✦ BERGAMOT", fill="#FFFFFF", font=font_tag)

    # Chip 2
    draw.rounded_rectangle([1030, 280, 1170, 325], radius=14, fill=(25, 28, 38, 220), outline=(247, 37, 92, 180), width=1)
    draw.text((1045, 295), "✦ BLACK ROSE", fill="#F08AA8", font=font_tag)

    # Chip 3
    draw.rounded_rectangle([730, 480, 880, 525], radius=14, fill=(25, 28, 38, 220), outline=(247, 37, 92, 180), width=1)
    draw.text((745, 495), "✦ AMBER WOOD", fill="#FFFFFF", font=font_tag)

    # 7. Save output
    os.makedirs("assets/images", exist_ok=True)
    img.save("assets/images/noria-preview.png", "PNG", quality=95)
    print("NORIA luxury preview image rendered successfully at assets/images/noria-preview.png")

if __name__ == "__main__":
    create_noria_image()
