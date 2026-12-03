
import random
import pygame
import configuracoes


def criar_buracos():
    buracos = []
    tamanho_buraco = 100
    espaco_x, espaco_y = 160, 130
    inicio_x, inicio_y = 190, 120

    for linha in range(3):
        for coluna in range(3):
            x = inicio_x + coluna * espaco_x
            y = inicio_y + linha * espaco_y

            buracos.append(pygame.Rect(x, y, tamanho_buraco, tamanho_buraco))

    return buracos


def mover_martelo(indice_martelo, tecla):
    linha = indice_martelo // 3
    coluna = indice_martelo % 3

    if tecla == pygame.K_LEFT and coluna > 0:
        return indice_martelo - 1

    if tecla == pygame.K_RIGHT and coluna < 2:
        return indice_martelo + 1

    if tecla == pygame.K_UP and linha > 0:
        return indice_martelo - 3

    if tecla == pygame.K_DOWN and linha < 2:
        return indice_martelo + 3

    return indice_martelo


def atualizar_toupeira(toupeira, agora, vidas, estado):
    if not toupeira["ativa"]:
        if agora - toupeira["tempo_inicio"] >= 500:

            # Escolher o tipo de toupeira
            toupeira["tipo"] = random.choices(
                ["normal", "dourada", "preta"],
                weights=[70, 20, 10],
                k=1
            )[0]

            # Definir a posição
            toupeira["indice"] = random.randint(0, 8)

            # Definir a duração
            if toupeira["tipo"] == "dourada":
                toupeira["duracao_atual"] = max(
                    400, int(toupeira["duracao"] * 0.6)
                )
            else:
                toupeira["duracao_atual"] = toupeira["duracao"]

            toupeira["ativa"] = True
            toupeira["tempo_inicio"] = agora

    else:
        if agora - toupeira["tempo_inicio"] >= toupeira["duracao_atual"]:

            # Só a toupeira normal retira uma vida ao escapar
            if toupeira["tipo"] == "normal":
                vidas -= 1

            toupeira["ativa"] = False
            toupeira["tempo_inicio"] = agora

            if vidas <= 0:
                vidas = 0
                estado = "fim"

    return vidas, estado


def desenhar_inicio(ecra, fonte, fonte_grande):
    txt_titulo = fonte_grande.render("TOUPEIRAS", True, (255, 255, 255))
    txt_mover = fonte.render("Setas: mover o martelo", True, (235, 235, 235))
    txt_acertar = fonte.render("ESPAÇO: acertar (+1 ponto)", True, (235, 235, 235))
    txt_vidas = fonte.render("Toupeira normal: se escapar -1 vida", True, (235, 235, 235))
    txt_comecar = fonte.render("Carrega em ENTER para começar", True, (255, 220, 80))

    ecra.blit(txt_titulo, (configuracoes.LARGURA // 2 - txt_titulo.get_width() // 2, 120))
    ecra.blit(txt_mover, (configuracoes.LARGURA // 2 - txt_mover.get_width() // 2, 220))
    ecra.blit(txt_acertar, (configuracoes.LARGURA // 2 - txt_acertar.get_width() // 2, 265))
    ecra.blit(txt_vidas, (configuracoes.LARGURA // 2 - txt_vidas.get_width() // 2, 310))
    ecra.blit(txt_comecar, (configuracoes.LARGURA // 2 - txt_comecar.get_width() // 2, 395))


def desenhar_jogo(ecra, fonte, buracos, toupeira, indice_martelo,
                  pontos, recorde, vidas, agora, tempo_acerto):

    cor_martelo = (255, 220, 60) if agora - tempo_acerto < 150 else (220, 50, 50)

    for i, buraco in enumerate(buracos):
        pygame.draw.ellipse(ecra, (25, 25, 25), buraco)

        if toupeira["ativa"] and toupeira["indice"] == i:

            centro = buraco.center

            # Escolher a cor da toupeira
            if toupeira["tipo"] == "normal":
                cor = (150, 95, 45)

            elif toupeira["tipo"] == "dourada":
                cor = (255, 200, 0)

            else:
                cor = (15, 15, 15)

            pygame.draw.circle(ecra, cor, centro, 34)

            # Olhos
            if toupeira["tipo"] == "preta":
                cor_olhos = (255, 255, 255)
            else:
                cor_olhos = (20, 20, 20)

            pygame.draw.circle(ecra, cor_olhos, (centro[0] - 10, centro[1] - 6), 4)
            pygame.draw.circle(ecra, cor_olhos, (centro[0] + 10, centro[1] - 6), 4)

        if indice_martelo == i:
            pygame.draw.rect(ecra, cor_martelo, buraco.inflate(-24, -24), 4)

    txt_pontos = fonte.render(f"Pontos: {pontos}", True, (255, 255, 255))
    txt_recorde = fonte.render(f"Recorde: {recorde}", True, (255, 220, 80))
    txt_vidas = fonte.render(f"Vidas: {vidas}", True, (255, 255, 255))

    ecra.blit(txt_pontos, (20, 15))
    ecra.blit(txt_recorde, (configuracoes.LARGURA // 2 - txt_recorde.get_width() // 2, 15))
    ecra.blit(txt_vidas, (configuracoes.LARGURA - 140, 15))


def desenhar_fim(ecra, fonte, fonte_grande, pontos, recorde):
    txt_fim = fonte_grande.render("Fim de jogo", True, (255, 90, 90))
    txt_final = fonte.render(f"Pontuação final: {pontos}", True, (255, 255, 255))
    txt_recorde = fonte.render(f"Recorde da sessão: {recorde}", True, (255, 220, 80))
    txt_recomecar = fonte.render("Carrega em R para recomeçar", True, (210, 210, 210))

    ecra.blit(txt_fim, (configuracoes.LARGURA // 2 - txt_fim.get_width() // 2, 165))
    ecra.blit(txt_final, (configuracoes.LARGURA // 2 - txt_final.get_width() // 2, 245))
    ecra.blit(txt_recorde, (configuracoes.LARGURA // 2 - txt_recorde.get_width() // 2, 290))
    ecra.blit(txt_recomecar, (configuracoes.LARGURA // 2 - txt_recomecar.get_width() // 2, 355))


pygame.init()

ecra = pygame.display.set_mode((configuracoes.LARGURA, configuracoes.ALTURA))
pygame.display.set_caption("Toupeiras")

relogio = pygame.time.Clock()

fundo = pygame.image.load("assets/grama.png").convert()
fundo = pygame.transform.scale(fundo, (configuracoes.LARGURA, configuracoes.ALTURA))

fonte = pygame.font.SysFont(None, 36)
fonte_grande = pygame.font.SysFont(None, 64)

buracos = criar_buracos()
indice_martelo = 4

toupeira = {
    "indice": 0,
    "ativa": False,
    "tipo": "normal",
    "tempo_inicio": 0,
    "duracao": configuracoes.DURACAO_INICIAL,
    "duracao_atual": configuracoes.DURACAO_INICIAL,
}

pontos = 0
recorde = 0
vidas = 3

tempo_acerto = -1000

estado = "inicio"
a_correr = True


while a_correr:
    agora = pygame.time.get_ticks()

    # 1. Eventos
    for evento in pygame.event.get():

        if evento.type == pygame.QUIT:
            a_correr = False

        if evento.type == pygame.KEYDOWN:

            if evento.key == pygame.K_ESCAPE:
                a_correr = False

            elif estado == "inicio":

                if evento.key in (pygame.K_RETURN, pygame.K_KP_ENTER, pygame.K_SPACE):
                    pontos = 0
                    vidas = 3
                    indice_martelo = 4

                    toupeira["ativa"] = False
                    toupeira["tempo_inicio"] = agora
                    toupeira["duracao"] = configuracoes.DURACAO_INICIAL
                    toupeira["duracao_atual"] = configuracoes.DURACAO_INICIAL

                    estado = "a_jogar"

            elif estado == "a_jogar":

                indice_martelo = mover_martelo(indice_martelo, evento.key)

                if evento.key == pygame.K_SPACE and toupeira["ativa"]:

                    rect_martelo = buracos[indice_martelo]
                    rect_toupeira = buracos[toupeira["indice"]]

                    if rect_martelo.colliderect(rect_toupeira):

                        tempo_acerto = agora

                        if toupeira["tipo"] == "normal":
                            pontos += 1

                        elif toupeira["tipo"] == "dourada":
                            pontos += 2

                        elif toupeira["tipo"] == "preta":
                            vidas -= 1

                        if pontos > recorde:
                            recorde = pontos

                        # A toupeira desaparece depois de ser atingida
                        toupeira["ativa"] = False
                        toupeira["tempo_inicio"] = agora

                        # Aumentar a dificuldade ao acertar nas toupeiras seguras
                        if toupeira["tipo"] != "preta":
                            toupeira["duracao"] = max(
                                configuracoes.DURACAO_MINIMA,
                                toupeira["duracao"] - 60
                            )

                        if vidas <= 0:
                            vidas = 0
                            estado = "fim"

            elif estado == "fim" and evento.key == pygame.K_r:

                pontos = 0
                vidas = 3
                indice_martelo = 4

                toupeira["ativa"] = False
                toupeira["tempo_inicio"] = agora
                toupeira["duracao"] = configuracoes.DURACAO_INICIAL
                toupeira["duracao_atual"] = configuracoes.DURACAO_INICIAL

                estado = "a_jogar"

    # 2. Atualizar
    if estado == "a_jogar":
        vidas, estado = atualizar_toupeira(toupeira, agora, vidas, estado)

    # 3. Desenhar
    ecra.blit(fundo, (0, 0))

    if estado == "inicio":
        desenhar_inicio(ecra, fonte, fonte_grande)

    elif estado == "a_jogar":
        desenhar_jogo(
            ecra, fonte, buracos, toupeira,
            indice_martelo, pontos, recorde,
            vidas, agora, tempo_acerto
        )

    elif estado == "fim":
        desenhar_fim(ecra, fonte, fonte_grande, pontos, recorde)

    pygame.display.flip()
    relogio.tick(60)


pygame.quit()
