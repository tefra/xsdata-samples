from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.reference import Reference

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


@dataclass(kw_only=True)
class EnergyRateReference(Reference):
    class Meta:
        name = "_EnergyRateReference"

    target_class: str = field(
        init=False,
        default="aegi:EnergyRate",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
