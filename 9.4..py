from PIL import Image, ImageDraw

img = Image.open("1.jpg")

draw = ImageDraw.Draw(img)

draw.text((50, 50), "Watermark", fill="white")

img.save("watermark.jpg")


