from dataclasses import dataclass

from Options import Choice, OptionGroup, PerGameCommonOptions, Range, Toggle


class Goal(Choice):
    """
    Winning condition.
    """
    display_name = "Goal"

    night5 = 0
    night6 = 1
    custom_night = 2

    default = night6

class RequiredAiLevelInCustomNightToWin(Range):
    """
    This option only affects if the winning condition is set to custom night.
    minimal: 0
    maximal: 20
    """
    display_name = "Minimal required AI Level In Custom Night"

    range_start = 0
    range_end = 20

    default = 10


@dataclass
class FNaFOptions(PerGameCommonOptions):
    goal: Goal
    min_required_ai_level: RequiredAiLevelInCustomNightToWin
