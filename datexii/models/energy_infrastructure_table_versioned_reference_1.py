from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.versioned_reference import VersionedReference

__NAMESPACE__ = "http://datex2.eu/schema/3/energyInfrastructure"


@dataclass(kw_only=True)
class EnergyInfrastructureTableVersionedReference1(VersionedReference):
    class Meta:
        name = "_EnergyInfrastructureTableVersionedReference"

    target_class: str = field(
        init=False,
        default="egi:EnergyInfrastructureTable",
        metadata={
            "name": "targetClass",
            "type": "Attribute",
            "required": True,
        },
    )
