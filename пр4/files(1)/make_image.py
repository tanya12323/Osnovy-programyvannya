from PIL import Image, ImageDraw

def make_image(text, filename="image.png"):
    """pillow: створює картинку з написом."""
    image = Image.new("RGB", (300, 100), color="navy")
    draw = ImageDraw.Draw(image)
    draw.text((20, 40), text, fill="white")
    image.save(filename)
    return filename
