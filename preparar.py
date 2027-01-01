"""Prepara os arquivos da aula sem alterar os downloads do Pexels."""
from pathlib import Path
from tempfile import TemporaryDirectory

import cv2
import numpy as np

PASTA = Path(__file__).resolve().parent
# nome, largura, altura, quadros usados e taxa de quadros
VIDEOS = [
    ("praca", 1080, 820, 2164, 25),
    ("rua", 1280, 720, 1019, 30000 / 1001),
    ("saguao", 1080, 820, 341, 25),
]


def preparar(nome, largura, altura, total, fps, destino):
    arquivo = PASTA / f"{nome}-original.mp4"
    video = cv2.VideoCapture(str(arquivo))
    if not video.isOpened():
        raise SystemExit(f"Confira o nome e a pasta de {arquivo.name}.")
    if abs(video.get(cv2.CAP_PROP_FPS) - fps) > 0.1 or video.get(cv2.CAP_PROP_FRAME_COUNT) < total:
        video.release()
        raise SystemExit(f"Confira se baixou o vídeo certo e completo para {arquivo.name}.")

    saida = cv2.VideoWriter(str(destino / f"{nome}.mp4"),
                            cv2.VideoWriter_fourcc(*"mp4v"), fps, (largura, altura))
    try:
        if not saida.isOpened():
            raise SystemExit("Não foi possível gravar o MP4. Confira as permissões da pasta.")
        if nome == "saguao":
            # As juntas do piso servem de referência para compensar o movimento da câmera.
            ajustes = np.loadtxt(PASTA / "alinhamento.csv", delimiter=",").reshape(-1, 2, 3)
        for i in range(total):
            ok, quadro = video.read()
            if not ok:
                raise SystemExit(f"Falha no quadro {i} de {arquivo.name}. Baixe o vídeo novamente.")
            if quadro.shape[:2] != (1080, 1920):
                quadro = cv2.resize(quadro, (1920, 1080))
            if nome == "praca":
                quadro = quadro[40:852, 330:1400]
            elif nome == "saguao":
                j, resto = divmod(i, 10)
                matriz = ajustes[j].copy()
                if resto:
                    matriz += (ajustes[j + 1] - matriz) * (resto / 10)
                matriz[:, 2] *= 2
                quadro = cv2.warpAffine(quadro, matriz, (1920, 1080),
                                        flags=cv2.INTER_LINEAR | cv2.WARP_INVERSE_MAP)
                quadro = quadro[35:1077, 274:1646]
            quadro = cv2.resize(quadro, (largura, altura), interpolation=cv2.INTER_AREA)
            saida.write(quadro)
    finally:
        video.release()
        saida.release()


def main():
    with TemporaryDirectory(dir=PASTA) as pasta:
        destino = Path(pasta)
        for dados in VIDEOS:
            print(f"Preparando {dados[0]}.mp4...", flush=True)
            preparar(*dados, destino)
        video = cv2.VideoCapture(str(destino / "praca.mp4"))
        video.set(cv2.CAP_PROP_POS_FRAMES, 400)
        ok, foto = video.read()
        video.release()
        if not ok or not cv2.imwrite(str(destino / "praca.jpg"), foto, [cv2.IMWRITE_JPEG_QUALITY, 97]):
            raise SystemExit("Não foi possível salvar a foto da praça.")
        for arquivo in destino.iterdir():
            arquivo.replace(PASTA / arquivo.name)
    print("Tudo pronto. Agora execute abrir.py.")


if __name__ == "__main__":
    main()
