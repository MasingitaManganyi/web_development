from PIL import Image, ImageFilter

img = Image.open("C:/Users/masin/PycharmProjects/PythonProject/ImageProcessing/Pokedox/pikachu.jpg")

#filter_img = img.filter(ImageFilter.BLUR)
#filter_img.save('blured_img.png', 'png')

gray_img = img.convert('L')
gray_img.save('grey.png', 'png')

#print(img.format)
#print(img.size)
#print(img.mode)
#print(dir(img))
#print(img.show())

