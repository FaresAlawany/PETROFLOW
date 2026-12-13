"""Master entry point exposing all 8 Manim Slide presentation scenes in order."""

from presentation.scenes_part1 import (
    Scene01_IntroParadox as _Scene01,
    Scene02_GalaxyAndAudit as _Scene02,
    Scene03_ConcentrationHHI as _Scene03,
    Scene04_DomesticCirculatory as _Scene04,
)
from presentation.scenes_part2 import (
    Scene05_RefiningBottleneck as _Scene05,
    Scene06_PricesAndCrackSpread as _Scene06,
    Scene07_SupplyShockSimulator as _Scene07,
    Scene08_Synthesis as _Scene08,
)


class Scene01_IntroParadox(_Scene01):
    pass


class Scene02_GalaxyAndAudit(_Scene02):
    pass


class Scene03_ConcentrationHHI(_Scene03):
    pass


class Scene04_DomesticCirculatory(_Scene04):
    pass


class Scene05_RefiningBottleneck(_Scene05):
    pass


class Scene06_PricesAndCrackSpread(_Scene06):
    pass


class Scene07_SupplyShockSimulator(_Scene07):
    pass


class Scene08_Synthesis(_Scene08):
    pass
