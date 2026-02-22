from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Entrance, Region

if TYPE_CHECKING:
    from .world import FNaFWorld

def create_and_connect_regions(world: FNaFWorld) -> None:
    create_all_regions(world)
    connect_regions(world)

def create_all_regions(world: FNaFWorld):
    main_menu = world.get_main_menu("main menu")
    night1 = world.get_region("Night 1")
    night2 = world.get_region("Night 2")
    night3 = world.get_region("Night 3")
    night4 = world.get_region("Night 4")
    night5 = world.get_region("Night 5")


    regions = [night1, night2, night3, night4, night5]

    if world.options.goal == "option_night6":
        night6 = world.get_region("Night 6")

    if world.options.goal == "option_custom_night":
        night6 = world.get_region("Night 6")
        custom_night = world.get_region("Custom Night")

def connect_regions(world: FNaFWorld):
    main_menu = world.get_main_menu("main menu")
    night1 = world.get_region("Night 1")
    night2 = world.get_region("Night 2")
    night3 = world.get_region("Night 3")
    night4 = world.get_region("Night 4")
    night5 = world.get_region("Night 5")

    main_menu.connect(night1, "main menu to Night 1")
    main_menu.connect(night2, "main menu to Night 2")
    main_menu.connect(night3, "main menu to Night 3")
    main_menu.connect(night4, "main menu to Night 4")
    main_menu.connect(night5, "main menu to Night 5")

    if world.options.goal == "option_night6":
        night6 = world.get_region("Night 6")
        main_menu.connect(night6, "main menu to Night 6")

    if world.options.goal == "option_custom_night":
        night6 = world.get_region("Night 6")
        custom_night = world.get_region("Custom Night")
        main_menu.connect(night6, "main menu to Night 6")
        main_menu.connect(custom_night, "main menu to Custom Night")