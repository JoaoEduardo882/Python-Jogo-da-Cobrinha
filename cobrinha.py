import pygame
import random
import time
from pygame.locals import *

# Configurações da janela
WINDOWS_WIDTH = 600
WINDOWS_HEIGHT = 600
BLOCK = 10

# Posição inicial
POS_INICIAL_X = WINDOWS_WIDTH // 2
POS_INICIAL_Y = WINDOWS_HEIGHT // 2

# Variáveis do jogo
pontos = 0
velocidade = 10

pygame.init()
pygame.font.init()

window = pygame.display.set_mode((WINDOWS_WIDTH, WINDOWS_HEIGHT))
pygame.display.set_caption("Jogo da Cobrinha")

fonte = pygame.font.SysFont("arial", 35, True, True)

clock = pygame.time.Clock()


def colisao(pos1, pos2):
    return pos1 == pos2


def verifica_margens(pos):
    return (
        pos[0] < 0
        or pos[0] >= WINDOWS_WIDTH
        or pos[1] < 0
        or pos[1] >= WINDOWS_HEIGHT
    )


def gera_pos_aleatoria():
    while True:
        x = random.randint(0, WINDOWS_WIDTH // BLOCK - 1) * BLOCK
        y = random.randint(0, WINDOWS_HEIGHT // BLOCK - 1) * BLOCK

        pos = (x, y)

        if pos not in cobra_pos and pos not in obstaculo_pos:
            return pos


def game_over():
    fonte_game_over = pygame.font.SysFont("arial", 60, True, True)

    texto = fonte_game_over.render(
        "GAME OVER", True, (255, 255, 255)
    )

    window.blit(texto, (110, 260))
    pygame.display.update()

    time.sleep(3)

    pygame.quit()
    quit()


# Cobra
cobra_pos = [
    (POS_INICIAL_X, POS_INICIAL_Y),
    (POS_INICIAL_X + BLOCK, POS_INICIAL_Y),
    (POS_INICIAL_X + 2 * BLOCK, POS_INICIAL_Y),
]

cobra_surface = pygame.Surface((BLOCK, BLOCK))
cobra_surface.fill((53, 59, 72))

# Maçã
maca_surface = pygame.Surface((BLOCK, BLOCK))
maca_surface.fill((255, 0, 0))

# Obstáculos
obstaculo_pos = []

obstaculo_surface = pygame.Surface((BLOCK, BLOCK))
obstaculo_surface.fill((0, 0, 0))

maca_pos = gera_pos_aleatoria()

direcao = K_LEFT

# Loop principal
while True:

    clock.tick(velocidade)

    # Eventos
    for evento in pygame.event.get():

        if evento.type == QUIT:
            pygame.quit()
            quit()

        elif evento.type == KEYDOWN:

            if evento.key == K_UP and direcao != K_DOWN:
                direcao = K_UP

            elif evento.key == K_DOWN and direcao != K_UP:
                direcao = K_DOWN

            elif evento.key == K_LEFT and direcao != K_RIGHT:
                direcao = K_LEFT

            elif evento.key == K_RIGHT and direcao != K_LEFT:
                direcao = K_RIGHT

    # Move o corpo
    for i in range(len(cobra_pos) - 1, 0, -1):
        cobra_pos[i] = cobra_pos[i - 1]

    # Move a cabeça
    x, y = cobra_pos[0]

    if direcao == K_RIGHT:
        x += BLOCK

    elif direcao == K_LEFT:
        x -= BLOCK

    elif direcao == K_UP:
        y -= BLOCK

    elif direcao == K_DOWN:
        y += BLOCK

    cobra_pos[0] = (x, y)

    # Colisão com bordas
    if verifica_margens(cobra_pos[0]):
        game_over()

    # Colisão com o próprio corpo
    for parte in cobra_pos[1:]:
        if colisao(cobra_pos[0], parte):
            game_over()

    # Colisão com obstáculos
    for obstaculo in obstaculo_pos:
        if colisao(cobra_pos[0], obstaculo):
            game_over()

    # Comeu a maçã
    if colisao(cobra_pos[0], maca_pos):

        cobra_pos.append(cobra_pos[-1])

        pontos += 1

        maca_pos = gera_pos_aleatoria()

        # Gera um obstáculo novo
        obstaculo_pos.append(gera_pos_aleatoria())

        # Aumenta velocidade a cada 5 pontos
        if pontos % 5 == 0:
            velocidade += 2

    # Desenha fundo
    window.fill((68, 189, 50))

    # Desenha maçã
    window.blit(maca_surface, maca_pos)

    # Desenha obstáculos
    for obstaculo in obstaculo_pos:
        window.blit(obstaculo_surface, obstaculo)

    # Desenha cobra
    for pos in cobra_pos:
        window.blit(cobra_surface, pos)

    # Pontuação
    texto = fonte.render(
        f"Pontos: {pontos}",
        True,
        (255, 255, 255)
    )

    window.blit(texto, (380, 20))

    pygame.display.update()