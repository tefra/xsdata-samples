from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.compliance_option_enum_2 import ComplianceOptionEnum2
from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.network_management_extension_type import (
    NetworkManagementExtensionType,
)
from datexii.models.operator_action import OperatorAction
from datexii.models.places_enum_2 import PlacesEnum2
from datexii.models.traffic_type_enum_2 import TrafficTypeEnum2
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class NetworkManagement(OperatorAction):
    compliance_option: ComplianceOptionEnum2 = field(
        metadata={
            "name": "complianceOption",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        }
    )
    applicable_for_traffic_direction: list[DirectionEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableForTrafficDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    applicable_for_traffic_type: list[TrafficTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableForTrafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    places_at_which_applicable: list[PlacesEnum2] = field(
        default_factory=list,
        metadata={
            "name": "placesAtWhichApplicable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    automatically_initiated: bool | None = field(
        default=None,
        metadata={
            "name": "automaticallyInitiated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    for_vehicles_with_characteristics_of: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "forVehiclesWithCharacteristicsOf",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    network_management_extension: NetworkManagementExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_networkManagementExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
