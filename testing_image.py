from PIL import Image, ImageFilter

img = Image.open("C:/Users/masin/PycharmProjects/PythonProject/ImageProcessing/Pokedox/bulbasaur.png")

#filter_img = img.filter(ImageFilter.BLUR)
#filter_img.save('blured.png', 'png')

#filter_img = img.filter(ImageFilter.SHARPEN)
#filter_img.save('sharpen.png', 'png')

gray_con = img.convert('L')
#cooked = gray_con.rotate(270)
#resize = gray_con.resize((100,100))
box = (100,100,300,300)
region = gray_con.crop(box)
region.save('graying.png', 'png')
#resize.save('graying.png', 'png')

#gray_con.show()