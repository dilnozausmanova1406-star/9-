from PIL import Image, ImageFilter

for i in range(1, 6):

    img = Image.open(f"{i}.jpg")

    new_img = img.filter(ImageFilter.CONTOUR)

    new_img.save(f"new_{i}.jpg")

print("Готово")