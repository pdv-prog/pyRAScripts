from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pycheevos.core.helpers import *
from pycheevos.core.constants import *
from notes_2428 import *

# Helper para verificar se está jogando ou no Boss (evita disparar em menus)
def is_in_game():
    # 0x1f = in game, 0x22 = Boss
    return (localizao_game == 0x1f) | (localizao_game == 0x22)

def complete_level(index_level_atual):
    # Verifica se o nível subiu E se estávamos no nível correto antes
    return (levels_games > value(index_level_atual)) & \
           (prior(levels_games) == value(index_level_atual))

def completar_game():
    # A lógica original apenas verificava se saiu do nível 20 (0x14).
    # Isso dispararia se o jogador resetasse o console.
    # Correção: Verificar se saiu do nível 20 E se foi para uma tela de final ou créditos (se houver).
    # Na falta de uma tela específica nos notes, garantimos que não é Game Over nem Menu.
    
    finished_level = (prior(levels_games) == 0x14) & (levels_games != 0x14)
    not_game_over = tela_de_game_over == 0x01 # 0x01 = in game
    not_menu = localizao_game != 0x1c # 0x1c = Menu selection
    
    return finished_level & not_game_over & not_menu

def gamegeless_level(index_fase):
    # Definimos o objetivo: completar a fase
    objective = trigger(complete_level(index_fase))

    # Definimos o fracasso: perder vida
    # Adicionamos is_in_game() para evitar resetar se a vida mudar durante loading/menus
    damage_taken = (health_bar < prior(health_bar)) & is_in_game() 
    
    # Resetar se morrer ou der Game Over
    death = (tela_de_game_over == 0x00) # 0x00 = game over
    
    # Resetar se o jogador sair da fase (voltar pro menu ou pular fase via password/cheat)
    # Se o nível atual não for a fase alvo E não for a próxima fase (transição de vitória), reseta.
    wrong_level = (levels_games != index_fase) & (levels_games != index_fase + 1)

    # Montagem da conquista:
    # Trigger: Completar
    # Reset: Tomar dano OU Morrer OU Estar na fase errada
    # Pause: Enquanto não estiver na fase alvo (opcional, para o ícone não ficar piscando)
    
    return objective & reset_if(damage_taken) & reset_if(death) & reset_if(wrong_level)