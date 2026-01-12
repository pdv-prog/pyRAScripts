from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pycheevos.core.helpers import *
from pycheevos.core.constants import *
from notes_2428 import *

def is_in_game():
    return (localizao_game == 0x1f) | (localizao_game == 0x22)

def complete_level(index_level_atual):
    return (levels_games > value(index_level_atual)) & \
           (prior(levels_games) == value(index_level_atual))

def completar_game():
    finished_level = (prior(levels_games) == 0x14) & (levels_games != 0x14)
    not_game_over = tela_de_game_over == 0x01 # 0x01 = in game
    not_menu = localizao_game != 0x1c # 0x1c = Menu selection
    
    return finished_level & not_game_over & not_menu

def gamegeless_level(index_fase):
    objective = trigger(complete_level(index_fase))

    damage_taken = (health_bar < prior(health_bar)) & is_in_game() 
    death = (tela_de_game_over == 0x00) # 0x00 = game over
    
    wrong_level = (levels_games != index_fase) & (levels_games != index_fase + 1)
    
    return objective & reset_if(damage_taken) & reset_if(death) & reset_if(wrong_level)