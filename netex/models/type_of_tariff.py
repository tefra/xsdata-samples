from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_tariff_value_structure import TypeOfTariffValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfTariff(TypeOfTariffValueStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
