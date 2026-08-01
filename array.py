import qrcode

img = qrcode.make("http://www.youtube.com/@lilyPatel-j9q")
img.save("my_youtube.png")
img.show()
