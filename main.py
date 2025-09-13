from tkinter import Tk, Canvas
from tkinter.filedialog import *
from PIL import Image, ImageDraw, ImageFont, ImageTk
import time

current_timestamp = time.time()

# Brillo (Luminancia) = 0.299 * R + 0.587 * G + 0.114 * B

escalaDeBrillo = "@#$%&WM#*oahkbdpqwmZO0QHCJUYXzcvunxrjft/\\|()1{}[]?-_+~<>i!lI;:,^`'. "

nombreImagen = askopenfilename()
im = Image.open(nombreImagen)

fuente = ImageFont.truetype("C:/Windows/Fonts/CascadiaCode.ttf", size=16)  # en Windows


char_w, char_h = fuente.getbbox("A")[2:4] # altura del caracter A

correccion = char_w / char_h # La correccion se hace porque cada caracter no suele tener una box cuadrada

print(correccion)

scale = 0.3 
new_w = int(im.width * scale)
new_h = int(im.height * scale * correccion)

im = im.resize((new_w, new_h))

ancho = im.size[0]
alto = im.size[1]

img_w = char_w * ancho
img_h = char_h * alto

#print(im.getbands())
print(im.size[0])
print(im.size[1])

# matriz_zeros_lc = [[0 for _ in range(im.size[0])] for _ in range(im.size[0])]

matriz_ascii = [["" for _ in range(ancho)] for _ in range(alto)]

#print(matriz_zeros_lc)

print("caracteres de escala de brillo " + str(len(escalaDeBrillo)))

rango_de_valores = 255 / len(escalaDeBrillo)

print("rango de valores " + str(rango_de_valores))

#print(escalaDeBrillo[68])

for i in range(alto):        
    for j in range(ancho):   
        pixel = im.getpixel((j, i))  # x=j, y=i
        brillo = 0.299 * pixel[0] + 0.587 * pixel[1] + 0.114 * pixel[2]
        cociente_entero = min(len(escalaDeBrillo) - 1, int(brillo // rango_de_valores))
        matriz_ascii[i][j] = escalaDeBrillo[cociente_entero]


# Convertir cada fila en string
lineas = ["".join(fila) for fila in matriz_ascii]

# Crear lienzo 
img_ascii = Image.new("RGB", (img_w, img_h), color="black")
dib = ImageDraw.Draw(img_ascii)

for i, linea in enumerate(lineas):
    dib.text((0, i * char_h), linea, font=fuente, fill="white")

#img_ascii.save(f"{nombreImagen}-ascii-{current_timestamp}.png")

'''
with open('ascci.txt', 'w') as archivo:
    for i in range(alto):        
        for j in range(ancho): 
            # Añade un salto de línea (\n) después de cada elemento
            archivo.write(matriz_ascii[i][j])
        archivo.write("\n")
'''
#im.show()