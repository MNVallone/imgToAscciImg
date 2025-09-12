from PIL import Image

# Brillo (Luminancia) = 0.299 * R + 0.587 * G + 0.114 * B

escalaDeBrillo = "@#$%&WM#*oahkbdpqwmZO0QLCJUYXzcvunxrjft/\|()1{}[]?-_+~<>i!lI;:,\"^`'."

im = Image.open("foto.jpeg")

print(im.getbands())
print(im.size[0])
print(im.size[1])

matriz_zeros_lc = [[0 for _ in range(im.size[0])] for _ in range(im.size[0])]

print(matriz_zeros_lc)

#im.show()