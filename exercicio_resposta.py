import cv2

fundo = cv2.imread("rua_vazia.png")
fundo = cv2.cvtColor(fundo, cv2.COLOR_BGR2GRAY)
video = cv2.VideoCapture("rua.mp4")

formato = cv2.VideoWriter_fourcc(*"mp4v")
saida = cv2.VideoWriter("contagem.mp4", formato, 30, (1280, 720))

while True:
    ok, quadro = video.read()
    if not ok:
        break

    cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
    diferenca = cv2.absdiff(fundo, cinza)
    diferenca = cv2.GaussianBlur(diferenca, (9, 9), 0)
    _, mascara = cv2.threshold(diferenca, 30, 255, cv2.THRESH_BINARY)
    mascara = cv2.dilate(mascara, None, iterations=3)

    contornos, _ = cv2.findContours(
        mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

    quantas = 0
    for contorno in contornos:
        if cv2.contourArea(contorno) > 800:
            x, y, w, h = cv2.boundingRect(contorno)
            cv2.rectangle(quadro, (x, y), (x + w, y + h), (0, 255, 0), 3)
            quantas = quantas + 1

    cv2.putText(quadro, str(quantas), (40, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 4)

    saida.write(quadro)
    cv2.imshow("Movimento", quadro)
    if cv2.waitKey(33) == ord("q"):
        break

video.release()
saida.release()
cv2.destroyAllWindows()
