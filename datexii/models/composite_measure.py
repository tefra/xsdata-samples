from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.measure import Measure

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class CompositeMeasure(Measure):
    measure: list[Measure] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
            "min_occurs": 2,
        },
    )
    composite_measure_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_compositeMeasureExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    version: str = field(
        metadata={
            "type": "Attribute",
        }
    )
