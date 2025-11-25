from PIL import Image, ImageFilter

img = Image.open("C:/Users/masin/PycharmProjects/PythonProject/ImageProcessing/Pokedox/nate-holland-w8WW1XIXSB4-unsplash.jpg")

img.thumbnail((400,400))
img.save('thumbnail.jpg')

print(img.size)