from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassControllableElementInSequenceRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    ControllableElementInSequence.
    """

    CONTROLLABLE_ELEMENT_IN_SEQUENCE = "ControllableElementInSequence"
