import cv2
import numpy as np

video = cv2.VideoCapture("saguao.mp4")
ok, quadro = video.read()
antes = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
calor = np.zeros(antes.shape)

while True:
    ok, proximo = video.read()
    if not ok:
        break

    quadro = proximo
    cinza = cv2.cvtColor(quadro, cv2.COLOR_BGR2GRAY)
    mudou = cv2.absdiff(antes, cinza) > 25
    calor = calor + mudou
    antes = cinza

video.release()
print("Maior valor:", calor.max())

mapa = cv2.GaussianBlur(calor, (0, 0), 12)
mapa = mapa / mapa.max() * 255
mapa = mapa.astype("uint8")
cores = cv2.applyColorMap(mapa, cv2.COLORMAP_JET)

final = cv2.addWeighted(quadro, 0.6, cores, 0.4, 0)
cv2.imwrite("calor.png", final)
