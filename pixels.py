import cv2

foto = cv2.imread("praca.jpg")
print(foto[448, 880])
print(foto[0, 540])
print(foto.dtype)

vermelho = foto[:, :, 2]
cv2.imshow("Vermelho", vermelho)

foto[0:150, 0:300] = [0, 0, 255]
cv2.imshow("Foto", foto)
cv2.waitKey(0)
cv2.destroyAllWindows()
