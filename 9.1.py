 from PIL import Image
image = Image.open("cat.jpg")
image.show()
print("Размер:", image.size)
print("Формат:", image.format)
print("Цветовая модель:", image.mode)