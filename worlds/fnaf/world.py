from collections.abc import Mapping
from typing import Any

from worlds.AutoWorld import World
from . import items, locations, regions, rules, web_world
from . import options as  fnaf_options

class FNaFWorld(World):
    """
    Five Nights at Freddy's is a 2014 indie horror game made by Scott Cawthon.

    """
    game = "Five Nights at Freddy's"

    web = web_world.FNaFWebWorld

    options_dataclass = fnaf_options.FnaFOptions
    options: fnaf_options.FnaFOptions