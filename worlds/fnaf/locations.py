from typing import TYPE_CHECKING

from BaseClasses import ItemClassification, Location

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

# def create_all_locations(world: FNaFWorld) -> None:
#     create_regular_locations(world)
#     create_events(world)
#
# def create_regular_locations(world: FNaFWorld) -> None:
#