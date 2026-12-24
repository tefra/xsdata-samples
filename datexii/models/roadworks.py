from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.maintenance_vehicles import MaintenanceVehicles
from datexii.models.mobility import Mobility
from datexii.models.multilingual_string import MultilingualString
from datexii.models.operator_action import OperatorAction
from datexii.models.roadworks_duration_enum_2 import RoadworksDurationEnum2
from datexii.models.roadworks_extension_type import RoadworksExtensionType
from datexii.models.roadworks_scale_enum_2 import RoadworksScaleEnum2
from datexii.models.subjects import Subjects

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class Roadworks(OperatorAction):
    public_transport_alternative: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "publicTransportAlternative",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    roadworks_duration_classification: RoadworksDurationEnum2 | None = field(
        default=None,
        metadata={
            "name": "roadworksDurationClassification",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    roadworks_identifier: str | None = field(
        default=None,
        metadata={
            "name": "roadworksIdentifier",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
            "max_length": 1024,
        },
    )
    roadworks_scale: RoadworksScaleEnum2 | None = field(
        default=None,
        metadata={
            "name": "roadworksScale",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    under_traffic: bool | None = field(
        default=None,
        metadata={
            "name": "underTraffic",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    urgent_roadworks: bool | None = field(
        default=None,
        metadata={
            "name": "urgentRoadworks",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    mobility: Mobility | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    subjects: Subjects | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    maintenance_vehicles: MaintenanceVehicles | None = field(
        default=None,
        metadata={
            "name": "maintenanceVehicles",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    roadworks_extension: RoadworksExtensionType | None = field(
        default=None,
        metadata={
            "name": "_roadworksExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
