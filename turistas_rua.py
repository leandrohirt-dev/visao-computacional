import cv2
import numpy as np

video = cv2.VideoCapture("rua.mp4")
total = int(video.get(cv2.CAP_PROP_FRAME_COUNT))
quadros = []

for n in range(0, total, 36):
    video.set(cv2.CAP_PROP_POS_FRAMES, n)
    ok, quadro = video.read()
    if ok:
        quadros.append(quadro)

video.release()
print("Quadros:", len(quadros))

vazia = np.median(quadros, axis=0)
print(vazia.dtype)

vazia = vazia.astype("uint8")
cv2.imwrite("rua_vazia.png", vazia)
