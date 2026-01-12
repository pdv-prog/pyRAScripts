from pycheevos.models.set import AchievementSet
from pycheevos.models.achievement import Achievement
from pycheevos.core.helpers import *
from pycheevos.core.constants import *
from notes_2428 import *

def complete_level(index_level_atual):
    return (levels_games > value(index_level_atual)) & (prior(levels_games) == value(index_level_atual))

def completar_game():
    return (prior(levels_games) == 0x14) & (levels_games != 0x14)

def gamegeless_level(index_fase):
    start = (levels_games == index_fase)
    complete = trigger(complete_level(index_fase))

    no_damage = reset_if(health_bar < prior(health_bar))

    stay_in_level = reset_if((levels_games != index_fase) & (levels_games != index_fase + 1))

    return start & complete & no_damage & stay_in_level

