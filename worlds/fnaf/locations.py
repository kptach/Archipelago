from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location
from .options import Goal
from . import items

if TYPE_CHECKING:
    from .world import FNaFWorld

LOCATION_NAME_TO_ID = {
    "Night 1 beaten": 1,
    "Night 2 beaten": 2,
    "Night 3 beaten": 3,
    "Night 4 beaten": 4,
    "Night 5 beaten": 5,
    "Night 6 beaten": 6,
    "Custom Night beaten": 7,
    "boop": 8
}

class FNaFLocation(Location):
    game = "Five Nights at Freddy's"

def get_location_names_with_ids(location_names: list[str]) -> dict[str, int | None]:
    return {location_name: LOCATION_NAME_TO_ID[location_name] for location_name in location_names}

def create_all_locations(world: FNaFWorld) -> None:
    create_regular_locations(world)
    create_events(world)

def create_regular_locations(world: FNaFWorld) -> None:
    main_menu = world.get_region("main menu")
    office = world.get_region("Office")
    night1 = world.get_region("Night 1")
    night2 = world.get_region("Night 2")
    night3 = world.get_region("Night 3")
    night4 = world.get_region("Night 4")

    office_locations = get_location_names_with_ids(["boop"])
    night1_locations = get_location_names_with_ids(["Night 1 beaten"])
    night2_locations = get_location_names_with_ids(["Night 2 beaten"])
    night3_locations = get_location_names_with_ids(["Night 3 beaten"])
    night4_locations = get_location_names_with_ids(["Night 4 beaten"])


    office.add_locations(office_locations, FNaFLocation)
    night1.add_locations(night1_locations, FNaFLocation)
    night2.add_locations(night2_locations, FNaFLocation)
    night3.add_locations(night3_locations, FNaFLocation)
    night4.add_locations(night4_locations, FNaFLocation)



def create_events(world: FNaFWorld) -> None:
    goal = world.options.goal.value
    if goal == Goal.option_night5:
        night5 = world.get_region("Night 5")
        night5.add_event(
            "Night 5 Defeated", "Victory", location_type=FNaFLocation, item_type=items.FNaFItem
        )

    elif goal == Goal.option_night6:
        night5 = world.get_region("Night 5")
        night5_locations = get_location_names_with_ids(["Night 5 beaten"])
        night5.add_locations(night5_locations, FNaFLocation)
        night6 = world.get_region("Night 6")
        night6.add_event(
            "Night 6 Defeated", "Victory", location_type=FNaFLocation, item_type=items.FNaFItem
        )

    elif goal == Goal.option_custom_night:
        night5 = world.get_region("Night 5")
        night5_locations = get_location_names_with_ids(["Night 5 beaten"])
        night5.add_locations(night5_locations, FNaFLocation)
        night6 = world.get_region("Night 6")
        night6_locations = get_location_names_with_ids(["Night 6 beaten"])
        night6.add_locations(night6_locations, FNaFLocation)
        custom_night = world.get_region("Custom Night")
        custom_night.add_event(
            "Custom Night Defeated", "Victory", location_type=FNaFLocation, item_type=items.FNaFItem
        )
