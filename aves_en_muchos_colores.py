import cv2
import numpy as np

# Cargar imagen desde el archivo
img = cv2.imread(r"D:\Tecnicatura_IA\3er año\SEMINARIO\pajaritos.jpg")  
print(img.shape if img is not None else 'No se pudo leer la imagen')

# Escala de grises

gris = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
cv2.imwrite("imagen_gris.jpg", gris)

# Negativo en color (de la imagen original)

negativo_color = 255 - img
cv2.imwrite("imagen_negativa_color.jpg", negativo_color)

# Negativo en escala de grises

negativo_gris = 255 - gris
cv2.imwrite("imagen_negativa_gris.jpg", negativo_gris)


# Mostrar resultados (opcional)

cv2.imshow("Original", img)
cv2.imshow("Gris", gris)
cv2.imshow("Negativo Color", negativo_color)
cv2.imshow("Negativo Gris", negativo_gris)

cv2.waitKey(0)
cv2.destroyAllWindows()
