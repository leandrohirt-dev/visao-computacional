# Visão computacional com Python e OpenCV

Códigos, foto e vídeos da aula **OpenCV: Imagens e Vídeos com Python**, do Curso de Python Completo da Academify.

**[Baixar tudo em ZIP](https://github.com/leandrohirt-dev/visao-computacional/archive/refs/heads/main.zip)**

## Como começar

1. Baixe o ZIP e extraia a pasta. Se você usa Git, pode clonar o repositório:

   ```shell
   git clone https://github.com/leandrohirt-dev/visao-computacional.git
   ```

2. Abra a pasta no PyCharm.
3. No terminal, instale o OpenCV. O NumPy vem junto.

   ```shell
   pip install opencv-python
   ```

Os programas prontos já estão na pasta. Para digitar junto com a aula, crie os arquivos com outro nome, como `meu_abrir.py`, e mantenha todos na mesma pasta da foto e dos vídeos.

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

## Filmagens

Os vídeos vieram do Pexels: [praça](https://www.pexels.com/video/people-walking-near-the-royal-palace-in-turin-11479760/), [rua](https://www.pexels.com/video/4835653/) e [saguão](https://www.pexels.com/video/black-and-white-video-of-people-853889/).
