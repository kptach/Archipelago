from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import CollectionState
from worlds.generic.Rules import add_rule, set_rule

if TYPE_CHECKING:
    from .world import FNaFWorld

def set_all_rules(world: FNaFWorld) -> None:
    set_all_entrance_rules(world)
    #set_all_location_rules(world)
    set_completion_condition(world)

def set_all_entrance_rules(world: FNaFWorld) -> None:
    main_menu_to_night1 = world.get_entrance("main menu to Night 1")
    main_menu_to_night2 = world.get_entrance("main menu to Night 2")
    main_menu_to_night3 = world.get_entrance("main menu to Night 3")
    main_menu_to_night4 = world.get_entrance("main menu to Night 4")
    main_menu_to_night5 = world.get_entrance("main menu to Night 5")
    boop_access = world.get_entrance("boop access")

    def has_access_to_office(state: CollectionState) -> bool:
        return state.has_any(["Night 1 access", "Night 2 access", "Night 3 access", "Night 4 access", "Night 5 access"], world.player)
    set_rule(boop_access, has_access_to_office)

    set_rule(main_menu_to_night1, lambda state: state.has("Night 1 access", world.player))
    set_rule(main_menu_to_night2, lambda state: state.has("Night 2 access", world.player))
    set_rule(main_menu_to_night3, lambda state: state.has("Night 3 access", world.player))
    set_rule(main_menu_to_night4, lambda state: state.has("Night 4 access", world.player))
    set_rule(main_menu_to_night5, lambda state: state.has("Night 5 access", world.player))

    if world.options.goal == "option_night6":
        main_menu_to_night6 = world.get_entrance("main menu to Night 6")
        set_rule(main_menu_to_night6, lambda state: state.has("Night 6 access", world.player))

    if world.options.goal == "option_custom_night":
        main_menu_to_night6 = world.get_entrance("main menu to Night 6")
        set_rule(main_menu_to_night6, lambda state: state.has("Night 6 access", world.player))
        main_menu_to_custom_night = world.get_entrance("main menu to Custom Night")
        set_rule(main_menu_to_custom_night, lambda state: state.has("Custom Night access", world.player))

def set_completion_condition(world: FNaFWorld) -> None:
    if world.options.goal == "option_night5":
        world.multiworld.completion_condition[world.player] = lambda state: state.has("Night 5 access", world.player)

    if world.options.goal == "option_night6":
        world.multiworld.completion_condition[world.player] = lambda state: state.has("Night 6 access", world.player)
    if world.options.goal == "option_custom_night":
        min_ai_required_to_win = world.options.min_required_ai_level
        world.multiworld.completion_condition[world.player] = lambda state: state.has("Custom Night access", world.player)
