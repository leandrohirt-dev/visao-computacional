import cv2

foto = cv2.imread("praca.jpg")

cachorro = foto[400:530, 780:950].copy()
print(cachorro.shape)

grande = cv2.resize(cachorro, (680, 520))
print(grande.shape)
cv2.imwrite("cachorro.png", grande)

cinza = cv2.cvtColor(foto, cv2.COLOR_BGR2GRAY)
print(cinza.shape)

amarelo = (0, 255, 255)
cv2.rectangle(foto, (780, 400), (950, 530), amarelo, 4)
cv2.putText(foto, "Cachorro", (780, 385),
            cv2.FONT_HERSHEY_SIMPLEX, 1.2, amarelo, 3)

cv2.imshow("Cinza", cinza)
cv2.imshow("Foto", foto)
cv2.waitKey(0)
cv2.destroyAllWindows()
