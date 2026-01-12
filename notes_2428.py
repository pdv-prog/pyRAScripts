# Code Notes for Game ID 2428
# Source: 2428-User.txt

from pycheevos.core.helpers import *

# 0x00001c: [8-bit] Timer (milisegundos)
timer = byte(0x00001c)

# 0x00001d: [8-bit] Timer (segundos)
timer_2 = byte(0x00001d)

# 0x00001e: [8-bit] Timer (minutos)
timer_3 = byte(0x00001e)

# 0x00001f: [8-bit] Timer (horas)
timer_4 = byte(0x00001f)

# 0x000020: [8-bit] Batcinto
batcinto = byte(0x000020)
#0x00 = Batarang
#0x01 = Smoke bomb
#0x02 = Batcorda
#0x03 = Health potion

# 0x000021: [8-bit] Batarangs 
batarangs = byte(0x000021)
#0x00 = vazio até 0x09 = full

# 0x000022: [8-bit] Smoke bombs 
smoke_bombs = byte(0x000022)
#0x00 = vazio até 0x09 = full

# 0x000024: [8-bit] Health potions 
health_potions = byte(0x000024)
#0x00 = vazio até 0x09 = full

# 0x000025: [8-bit] Icone da barra de vida (robin)
icone_da_barra_de_vida = byte(0x000025)
#0x00 = invisivel
#0x01 = visivel

# 0x000028: [8-bit] Health bar
health_bar = byte(0x000028)
#max = 0x0c

# 0x0000e5: [8-bit] Icone da barra de vida (robin)
icone_da_barra_de_vida_2 = byte(0x0000e5)
#0x00 = invisivel
#0x01 = visivel

# 0x000210: [8-bit] Tela de game over
tela_de_game_over = byte(0x000210)
#0x01 = in game
#0x00 = game over

# 0x000218: [8-bit] Indicador musica
indicador_musica = byte(0x000218)
#0x00 = sem musica
#0x04 = som de escolha menu
#0x44 = musica de inicio
#0x16 = musica menu
#0x64 = musica de encerramento da fase
#0x22 = musica de game over
#0x24 = musica primeira fase
#0x1c = musica segunda fase
#0x3a = musica terceira fase

# 0x003d84: [8-bit] Game pause
game_pause = byte(0x003d84)
#0x00 = in game
#0x01 = pause

# 0x003d90: [8-bit] Menu selection
menu_selection = byte(0x003d90)

# 0x003d9c: [8-bit] Localização game
localizao_game = byte(0x003d9c)
#0x02 = Cacsine
#0x0e = Linguagem
#0x1c = Menu selection
#0x13 = New Game/ Password
#0x14 = Advanced mode/Password
#0x1f = in game
#0x22 = Boss

# 0x003da8: [8-bit] Levels games
levels_games = byte(0x003da8)
#0x00 = Level 1
#0x01 = Level 2
#0x02 = Level 3
#0x03 = Level 4
#0x04 = Level 5
#0x05 = Level 6
#0x06 = Level 7
#0x07 = Level 8
#0x08 = Level 9
#0x09 = Level 10
#0x0a = Level 11
#0x0b = Level 12
#0x0c = Level 13
#0x0d = Level 14
#0x0e = Level 15
#0x0f = Level 16
#0x10 = Level 17
#0x11 = Level 18
#0x12 = Level 19
#0x13 = Level 20
#0x14 = Level 21

# 0x003e12: [8-bit] controle - A
controle___a = byte(0x003e12)
#0x01 = ativa

# 0x003e13: [8-bit] controle - B
controle___b = byte(0x003e13)
#0x01 = ativa

# 0x003e14: [8-bit] controle - L
controle___l = byte(0x003e14)
#0x01 = ativa

# 0x003e15: [8-bit] controle - R
controle___r = byte(0x003e15)
#0x01 = ativa

# 0x003e16: [8-bit] controle - cima
controle___cima = byte(0x003e16)
#0x01 = ativa

# 0x003e17: [8-bit] controle - baixo
controle___baixo = byte(0x003e17)
#0x01 = ativa

# 0x003e18: [8-bit] controle - esquerda
controle___esquerda = byte(0x003e18)
#0x01 = ativa

# 0x003e19: [8-bit] controle - direita
controle___direita = byte(0x003e19)
#0x01 = ativa

# 0x004328: [8-bit] Batcinto em boss figth
batcinto_em_boss_figth = byte(0x004328)
#0x00 = Batarang
#0x01 = Smoke bomb
#0x02 = Batcorda
#0x03 = Health potion

# 0x004329: [8-bit] Batarangs em boss figth
batarangs_em_boss_figth = byte(0x004329)
#0x00 = vazio até 0x09 = full

# 0x00432a: [8-bit] Smoke bombs em boss figth
smoke_bombs_em_boss_figth = byte(0x00432a)
#0x00 = vazio até 0x09 = full

# 0x00432c: [8-bit] Health potions em boss figth
health_potions_em_boss_figth = byte(0x00432c)
#0x00 = vazio até 0x09 = full

# 0x004331: [8-bit] Health bar em boss figth
health_bar_em_boss_figth = byte(0x004331)
#max = 0x0c

# 0x008328: [8-bit] vida Level 2 (editavel)
vida_level_2 = byte(0x008328)

# 0x008334: [8-bit] vida Level 1 (editavel)
vida_level_1 = byte(0x008334)

# 0x008337: [8-bit] vida Level 2 (não editavel)
vida_level_2_2 = byte(0x008337)

# 0x008343: [8-bit] vida Level 1 (não editavel)
vida_level_1_2 = byte(0x008343)
