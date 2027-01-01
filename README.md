# Visão computacional com Python e OpenCV

Códigos da aula **OpenCV: Imagens e Vídeos com Python**, do Curso de Python Completo da Academify.

## Como começar

1. Baixe o projeto pelo GitHub ou use `git clone https://github.com/leandrohirt-dev/visao-computacional.git`.
2. Na aba **Materiais** da aula, abra cada link do Pexels. Baixe os três vídeos em Full HD (1920 × 1080) e salve na pasta de `preparar.py` com os nomes abaixo.

   | Vídeo | Nome do download |
   | --- | --- |
   | Praça | `praca-original.mp4` |
   | Rua | `rua-original.mp4` |
   | Saguão | `saguao-original.mp4` |

3. Abra a pasta no PyCharm e execute no terminal `pip install opencv-python`. O NumPy vem junto.
4. Execute `preparar.py` uma vez e espere aparecer “Tudo pronto”. Ele preserva os downloads e cria `praca.jpg`, `praca.mp4`, `rua.mp4` e `saguao.mp4`. Se repetir, ele substitui essas quatro saídas. Mantenha o arquivo `alinhamento.csv` no projeto. Ele corrige o movimento da câmera do saguão.
5. Execute `abrir.py`. Para digitar junto com a aula, crie seus programas com outros nomes na mesma pasta.

A compressão pode mudar alguns valores dos pixels e a contagem do mapa de calor. No teste com os arquivos preparados, o maior valor foi 54, enquanto na gravação foi 58. Isso é esperado. Confira se a foto tem o formato `(820, 1080, 3)` e se o vermelho predomina no colete do cachorro.

## Programas, na ordem da aula

| Arquivo | O que faz |
| --- | --- |
| `abrir.py` | Abre a foto e mostra o tipo e o formato |
| `pixels.py` | Lê pixels, separa o vermelho e pinta uma fatia |
| `brilho.py` | Compara a soma direta com a soma que respeita o limite |
| `editar.py` | Recorta, muda o tamanho, passa para cinza e desenha |
| `video.py` | Toca o vídeo quadro a quadro |
| `mediana.py` | Calcula a média e a mediana de um ponto |
| `turistas.py` | Cria `vazia.png`, a praça sem os turistas |
| `comparar.py` | Compara cada quadro com o anterior |
| `turistas_rua.py` | Cria `rua_vazia.png`, usada no próximo programa |
| `movimento.py` | Desenha as caixas e grava `caixas.mp4` |
| `calor.py` | Cria `calor.png`, o mapa de calor |

Execute `turistas_rua.py` antes de `movimento.py`. Na aula, ele é o próprio `turistas.py` com os nomes dos arquivos trocados.

Para fechar uma janela de imagem, clique nela e aperte qualquer tecla. Nas janelas de vídeo, aperte a letra `q`.

## Exercício

Conte as caixas de cada quadro e escreva o número no canto do vídeo. Tente fazer antes de abrir a resposta, em `exercicio_resposta.py`.

## Se algo der errado

- **`None` no lugar da imagem:** confira o nome e a pasta do arquivo. No Windows, evite acentos no nome.
- **Erro de divisão no `calor.py`:** use um vídeo com algum movimento. Se nada mudar, o maior valor é zero e a divisão não funciona.

Testado com Python 3.14, OpenCV 5.1 e NumPy 2.6.
