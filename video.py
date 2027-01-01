import cv2

video = cv2.VideoCapture("praca.mp4")
print(video.isOpened())
print(video.get(cv2.CAP_PROP_FPS))
print(video.get(cv2.CAP_PROP_FRAME_COUNT))

while True:
    ok, quadro = video.read()
    if not ok:
        break
    cv2.imshow("Video", quadro)
    if cv2.waitKey(40) == ord("q"):
        break

video.release()
cv2.destroyAllWindows()
