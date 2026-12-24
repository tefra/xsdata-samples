from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.compliance_option_enum_2 import ComplianceOptionEnum2
from datexii.models.direction_enum_2 import DirectionEnum2
from datexii.models.extension_type import ExtensionType
from datexii.models.operator_action_definition import OperatorActionDefinition
from datexii.models.places_enum_2 import PlacesEnum2
from datexii.models.traffic_type_enum_2 import TrafficTypeEnum2
from datexii.models.vehicle_characteristics import VehicleCharacteristics

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficManagementPlan"


@dataclass(kw_only=True)
class NetworkManagementDefinition(OperatorActionDefinition):
    compliance_option: ComplianceOptionEnum2 = field(
        metadata={
            "name": "complianceOption",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        }
    )
    applicable_for_traffic_direction: list[DirectionEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableForTrafficDirection",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    applicable_for_traffic_type: list[TrafficTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "applicableForTrafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    places_at_which_applicable: list[PlacesEnum2] = field(
        default_factory=list,
        metadata={
            "name": "placesAtWhichApplicable",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    automatically_initiated: bool | None = field(
        default=None,
        metadata={
            "name": "automaticallyInitiated",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    for_vehicles_with_characteristics_of: list[VehicleCharacteristics] = field(
        default_factory=list,
        metadata={
            "name": "forVehiclesWithCharacteristicsOf",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
    network_management_definition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_networkManagementDefinitionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficManagementPlan",
        },
    )
