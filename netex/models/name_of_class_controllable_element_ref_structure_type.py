from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassControllableElementRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ControllableElement.
    """

    CONTROLLABLE_ELEMENT = "ControllableElement"
