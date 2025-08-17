from PIL import Image


image = Image.open("monro.jpg")
rotated_image = image.rotate(45)
rotated_image.save("rotated.jpg")


print(image.mode) 
rgb_image = image.convert("RGB")
rgb_image.save("1.jpg")
print(rgb_image.mode) 
print(image.mode) 


print(image.mode) 
red, blue, green = rgb_image.split()

red.save("2.jpg")
blue.save("3.jpg")
green.save("5.jpg")

image = Image.open("monro.jpg")
image.save("new.jpg")
image.save("another.jpg", format="JPEG")


k = (50, 0, red.width, red.height)
c = red.crop(k)

c.save("9.jpg")


k2 = (25, 0, red.width-25, red.height)
c2 = red.crop(k2)

c2.save("11.jpg")


image1 = Image.open("9.jpg")
image2 = Image.open("11.jpg")
image3 = Image.blend(image1, image2, 0.5)

image3.save("10.jpg")



k3 = (0, 0, blue.width-50, blue.height)
c3 = blue.crop(k3)

c3.save("12.jpg")


k4 = (25, 0, blue.width-25, blue.height)
c4 = blue.crop(k4)

c4.save("13.jpg")

image4 = Image.open("12.jpg")
image5 = Image.open("13.jpg")
image6 = Image.blend(image4, image5, 0.5)

image6.save("14.jpg")



k5 = (25, 0, green.width-25, green.height)
c5 = green.crop(k5)

c5.save("15.jpg")


print(image.mode) 
image3, image6, c5 = image.split()  
new_image = Image.merge("RGB", (image3, image6, c5))
new_image.save("16.jpg")


print(image)


