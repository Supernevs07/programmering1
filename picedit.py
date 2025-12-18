from PIL import Image, ImageOps, ImageDraw

with Image.open("cb90.jpg") as sb90:
    sb90 = sb90.convert("RGB")
    sb90 = ImageOps.posterize(sb90, 2)
    sb90 = ImageOps.mirror(sb90)
    sb90.save("cb90_ny.jpg")


Blå=(33,70,139)
Röd=(174,28,40)
Vit=(255, 255, 255)

NedFlag = Image.new("RGB", (315, 210), Vit)
NedFlagr=ImageDraw.Draw(NedFlag)
NedFlagr.rectangle([(0, 0), (315, 70)],Röd)
NedFlagr.rectangle([(0, 140), (315, 210)],Blå)

NedFlag.save("NedFlag.jpg")