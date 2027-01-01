import cv2

foto = cv2.imread("praca.jpg")
print(foto[300, 300])

errada = foto + 60
print(errada[300, 300])
cv2.imshow("Soma direta", errada)

certa = cv2.convertScaleAbs(foto, beta=60)
print(certa[300, 300])
cv2.imshow("Com OpenCV", certa)

cv2.waitKey(0)
cv2.destroyAllWindows()
