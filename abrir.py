import cv2

foto = cv2.imread("praca.jpg")
print(type(foto))
print(foto.shape)

cv2.imshow("Foto", foto)
cv2.waitKey(0)
cv2.destroyAllWindows()
