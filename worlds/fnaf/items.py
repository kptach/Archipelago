from __future__ import annotations

from typing import TYPE_CHECKING

from BaseClasses import Item, ItemClassification
from .options import Goal
if TYPE_CHECKING:
    from .world import FNaFWorld

ITEM_NAME_TO_ID = {
    "Night 1 access": 1,
    "Night 2 access": 2,
    "Night 3 access": 3,
    "Night 4 access": 4,
    "Night 5 access": 5,
    "Night 6 access": 6,
    "Custom Night access": 7,
    "Nothing":8
}

DEFAULT_ITEM_CLASSIFICATIONS = {
    "Night 1 access": ItemClassification.progression,
    "Night 2 access": ItemClassification.progression,
    "Night 3 access": ItemClassification.progression,
    "Night 4 access": ItemClassification.progression,
    "Night 5 access": ItemClassification.progression,
    "Night 6 access": ItemClassification.progression,
    "Custom Night access": ItemClassification.progression,
    "Nothing": ItemClassification.filler,
}

class FNaFItem(Item):
    game = "Five Nights at Freddy's"

def get_random_filler_item_name(world: FNaFWorld) -> str:
    # if world.random.randint(0, 99) < world.options.trap_chance:
    #     return "Some Random Trap"
    return "Nothing"

def create_item_with_correct_classification(world: FNaFWorld, name: str) -> FNaFItem:
    classification = DEFAULT_ITEM_CLASSIFICATIONS[name]

    return FNaFItem(name, classification, ITEM_NAME_TO_ID[name], world.player)

def create_all_items(world: FNaFWorld) -> None:
    itempool: list[Item] = [
        world.create_item("Night 1 access"),
        world.create_item("Night 2 access"),
        world.create_item("Night 3 access"),
        world.create_item("Night 4 access"),
        world.create_item("Night 5 access")
    ]

    goal = world.options.goal.value

    if goal >= Goal.option_night6:
        itempool.append(world.create_item("Night 6 access"))

    if goal == Goal.option_custom_night:
        itempool.append(world.create_item("Custom Night access"))

    itempool.remove(world.create_item("Night 1 access"))
    
    number_of_items = len(itempool)
    number_of_unfilled_locations = len(world.multiworld.get_unfilled_locations(world.player))
    needed_number_of_filler_items = number_of_unfilled_locations - number_of_items
    itempool += [world.create_filler() for _ in range(needed_number_of_filler_items)]
    world.multiworld.itempool += itempool

    world.push_precollected(world.create_item("Night 1 access"))