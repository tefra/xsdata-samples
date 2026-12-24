from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class LocationCondition(Condition1):
    implemented_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "implementedLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_by_order: LocationReference | None = field(
        default=None,
        metadata={
            "name": "locationByOrder",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    traffic_impact_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "trafficImpactLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    location_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_locationConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
