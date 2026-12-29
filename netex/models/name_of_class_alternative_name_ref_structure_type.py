from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassAlternativeNameRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    AlternativeName.
    """

    ALTERNATIVE_NAME = "AlternativeName"
    ALTERNATIVE_QUAY_DESCRIPTOR = "AlternativeQuayDescriptor"
