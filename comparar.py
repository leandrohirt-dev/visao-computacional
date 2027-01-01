import cv2

video = cv2.VideoCapture("rua.mp4")
ok, quadro = video.read()
antes = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)

while True:
    ok, quadro = video.read()
    if not ok:
        break

    cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
    diferenca = cv2.absdiff(antes, cinza)
    _, mascara = cv2.threshold(diferenca, 25, 255, cv2.THRESH_BINARY)
    antes = cinza

    cv2.imshow("Movimento", mascara)
    if cv2.waitKey(33) == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
