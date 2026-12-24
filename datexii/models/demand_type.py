from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from datexii.models.calculation_type_enum_2 import CalculationTypeEnum2
from datexii.models.extension_type import ExtensionType

__NAMESPACE__ = "http://datex2.eu/schema/3/parking"


@dataclass(kw_only=True)
class DemandType:
    creation_time: XmlDateTime = field(
        metadata={
            "name": "creationTime",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        }
    )
    occupancy_calculation: list[CalculationTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "occupancyCalculation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
            "min_occurs": 1,
        },
    )
    count: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    percentage: float | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
    demand_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_demandTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/parking",
        },
    )
