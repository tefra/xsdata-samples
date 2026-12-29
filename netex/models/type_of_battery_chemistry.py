from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_battery_chemistry_value_structure import (
    TypeOfBatteryChemistryValueStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfBatteryChemistry(TypeOfBatteryChemistryValueStructure):
    """
    A classification of a BATTERY CHEMISTRY +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
