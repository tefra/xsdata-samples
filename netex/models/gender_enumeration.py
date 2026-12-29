from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class GenderEnumeration(StrEnum):
    """
    Allowed values for Gender.

    Attributes:
        FEMALE:
        MALE:
        UNSPECIFIED: +v1.2.2
    """

    FEMALE = "female"
    MALE = "male"
    UNSPECIFIED = "unspecified"
