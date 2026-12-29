from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class SystemOfUnits(StrEnum):
    """
    System of units.

    Attributes:
        SI_METRES: All measurements are SI metric. Distance = Metres
            Length = Metres Weight = Kilos Speed = Metres per second.
        SI_KILOMETRES_AND_METRES: All measurements are SI Distance =
            Kilometres Length = Metres Weight = Kilos Speed = Metres per
            second.
        OTHER:
    """

    SI_METRES = "SiMetres"
    SI_KILOMETRES_AND_METRES = "SiKilometresAndMetres"
    OTHER = "Other"
