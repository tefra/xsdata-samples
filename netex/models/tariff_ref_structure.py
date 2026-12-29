from __future__ import annotations

from dataclasses import dataclass, field

from .name_of_class_tariff_ref_structure_type import (
    NameOfClassTariffRefStructureType,
)
from .version_of_object_ref_structure import VersionOfObjectRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TariffRefStructure(VersionOfObjectRefStructure):
    """
    Type for Reference to a TARIFF.

    Attributes:
        name_of_ref_class: Automatic reference class for
            TariffRefStructure
    """

    name_of_ref_class: NameOfClassTariffRefStructureType = field(
        default=NameOfClassTariffRefStructureType.TARIFF,
        metadata={
            "name": "nameOfRefClass",
            "type": "Attribute",
        },
    )
