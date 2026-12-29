from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassHeadingSignRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    HeadingSign.
    """

    HEADING_SIGN = "HeadingSign"
    SIGN_EQUIPMENT = "SignEquipment"
