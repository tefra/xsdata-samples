from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassGeneralSignRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    GeneralSign.
    """

    GENERAL_SIGN = "GeneralSign"
    SIGN_EQUIPMENT = "SignEquipment"
