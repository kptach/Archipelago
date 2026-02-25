from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Region
from .options import Goal

if TYPE_CHECKING:
    from .world import FNaFWorld


def create_and_connect_regions(world: FNaFWorld) -> None:
    player = world.player
    multiworld = world.multiworld

    # CREATE REGIONS FIRST
    main_menu = Region("main menu", player, multiworld)
    office = Region("Office", player, multiworld, )
    night1 = Region("Night 1", player, multiworld)
    night2 = Region("Night 2", player, multiworld)
    night3 = Region("Night 3", player, multiworld)
    night4 = Region("Night 4", player, multiworld)
    night5 = Region("Night 5", player, multiworld)

    regions = [
        main_menu, office,
        night1, night2, night3, night4, night5
    ]

    goal = world.options.goal.value

    if goal >= Goal.option_night6:
        night6 = Region("Night 6", player, multiworld)
        regions.append(night6)

    if goal == Goal.option_custom_night:
        custom_night = Region("Custom Night", player, multiworld)
        regions.append(custom_night)

    multiworld.regions += regions

    main_menu = world.get_region("main menu")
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

    if goal >= Goal.option_night6:
        night6 = world.get_region("Night 6")
        main_menu.connect(night6, "main menu to Night 6")
        night6.connect(office, "Night 6 to Office")

    if goal == Goal.option_custom_night:
        custom_night = world.get_region("Custom Night")
        main_menu.connect(custom_night, "main menu to Custom Night")
        custom_night.connect(office, "Custom Night to Office")