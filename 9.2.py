from PIL import Image

img = Image.open("1.jpg")


small = img.resize((img.width // 3, img.height // 3))
small.save("small.jpg")


mirror = img.transpose(Image.FLIP_LEFT_RIGHT)
mirror.save("mirror.jpg")


flip = img.transpose(Image.FLIP_TOP_BOTTOM)
flip.save("flip.jpg")
