from BaseClasses import Tutorial
from worlds.AutoWorld import WebWorld

class FNaFWebWorld(WebWorld):
    game = "Five Nights at Freddy's"

    theme = "stone"

    setup_en = Tutorial(
        "Multiworld Setup Guide",
        "A guide to setting up Five Nights at Freddy's for MultiWorld.",
        "English",
        "setup_en.md",
        "setup/en",
        ["kptach"]
    )

    tutorials = [setup_en]