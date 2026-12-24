from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.physical_quantity import PhysicalQuantity

__NAMESPACE__ = "http://datex2.eu/schema/3/roadTrafficData"


@dataclass(kw_only=True)
class SiteMeasurementsIndexPhysicalQuantity:
    class Meta:
        name = "_SiteMeasurementsIndexPhysicalQuantity"

    physical_quantity: PhysicalQuantity = field(
        metadata={
            "name": "physicalQuantity",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/roadTrafficData",
        }
    )
    index: int = field(
        metadata={
            "type": "Attribute",
        }
    )
