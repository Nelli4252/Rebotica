from PIL import  Image, ImageFilter, ImageEnhance

picture = Image.open(r"C:\Users\Пользователь\Desktop\щен1\_DSC1935.JPG").resize((500,350))

picture.show()

print("размер",picture.size)
print("формат",picture.format)
print("режим цвета",picture.mode)

obrez_picture = picture.crop((144,23,521,331))
# obrez_picture.show()

razm = picture.filter(ImageFilter.BLUR)
razm = razm.filter(ImageFilter.BLUR)
razm = razm.filter(ImageFilter.BLUR)
# razm.show()

gauss = picture.filter(ImageFilter.GaussianBlur(radius=30))
# gauss.show()

light = ImageEnhance.Brightness(picture)
lighter = light.enhance(2.5)
darker = light.enhance(0.5)
# lighter.show()
# darker.show()

light = ImageEnhance.Contrast(picture)
lighter = light.enhance(3.5)
darker = light.enhance(1.9)
lighter.show()
# darker.show()
# light.enhance(-1)
# инверт
lighter.save("Light.PNG")






































