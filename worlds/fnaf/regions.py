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
    office = world.get_region("Office")
    night1 = world.get_region("Night 1")
    night2 = world.get_region("Night 2")
    night3 = world.get_region("Night 3")
    night4 = world.get_region("Night 4")
    night5 = world.get_region("Night 5")

    regions = [main_menu, office, night1, night2, night3, night4, night5]

    if world.options.goal == "night6":
        night6 = world.get_region("Night 6")

    if world.options.goal == "custom_night":
        night6 = world.get_region("Night 6")
        custom_night = world.get_region("Custom Night")

def connect_regions(world: FNaFWorld):
    main_menu = world.get_main_menu("main menu")
    office = world.get_region("Office")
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

    night1.connect(office, "Night 1 to Office")
    night2.connect(office, "Night 2 to Office")
    night3.connect(office, "Night 3 to Office")
    night4.connect(office, "Night 4 to Office")
    night5.connect(office, "Night 5 to Office")

    if world.options.goal == "night6":
        night6 = world.get_region("Night 6")
        main_menu.connect(night6, "main menu to Night 6")
        night6.connect(office, "Night 6 to Office")

    if world.options.goal == "custom_night":
        night6 = world.get_region("Night 6")
        custom_night = world.get_region("Custom Night")
        main_menu.connect(night6, "main menu to Night 6")
        main_menu.connect(custom_night, "main menu to Custom Night")
        night6.connect(office, "Night 6 to Office")
        custom_night.connect(office, "Custom Night to Office")