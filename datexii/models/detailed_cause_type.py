from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.abnormal_traffic_type_enum_2 import (
    AbnormalTrafficTypeEnum2,
)
from datexii.models.accident_type_enum_2 import AccidentTypeEnum2
from datexii.models.animal_presence_type_enum_2 import AnimalPresenceTypeEnum2
from datexii.models.authority_operation_type_enum_2 import (
    AuthorityOperationTypeEnum2,
)
from datexii.models.construction_work_type_enum_2 import (
    ConstructionWorkTypeEnum2,
)
from datexii.models.disturbance_activity_type_enum_2 import (
    DisturbanceActivityTypeEnum2,
)
from datexii.models.driving_condition_type_enum_2 import (
    DrivingConditionTypeEnum2,
)
from datexii.models.environmental_obstruction_type_enum_2 import (
    EnvironmentalObstructionTypeEnum2,
)
from datexii.models.equipment_or_system_fault_type_enum_2 import (
    EquipmentOrSystemFaultTypeEnum2,
)
from datexii.models.extension_type import ExtensionType
from datexii.models.general_instruction_to_road_users_type_enum_2 import (
    GeneralInstructionToRoadUsersTypeEnum2,
)
from datexii.models.general_network_management_type_enum_2 import (
    GeneralNetworkManagementTypeEnum2,
)
from datexii.models.infrastructure_damage_type_enum_2 import (
    InfrastructureDamageTypeEnum2,
)
from datexii.models.non_weather_related_road_condition_type_enum_2 import (
    NonWeatherRelatedRoadConditionTypeEnum2,
)
from datexii.models.obstruction_type_enum_2 import ObstructionTypeEnum2
from datexii.models.poor_environment_type_enum_2 import (
    PoorEnvironmentTypeEnum2,
)
from datexii.models.public_event_type_enum_2 import PublicEventTypeEnum2
from datexii.models.rerouting_management_type_enum_2 import (
    ReroutingManagementTypeEnum2,
)
from datexii.models.road_maintenance_type_enum_2 import (
    RoadMaintenanceTypeEnum2,
)
from datexii.models.road_operator_service_disruption_type_enum_2 import (
    RoadOperatorServiceDisruptionTypeEnum2,
)
from datexii.models.road_or_carriageway_or_lane_management_type_enum_2 import (
    RoadOrCarriagewayOrLaneManagementTypeEnum2,
)
from datexii.models.roadside_assistance_type_enum_2 import (
    RoadsideAssistanceTypeEnum2,
)
from datexii.models.service_disruption_type_enum_2 import (
    ServiceDisruptionTypeEnum2,
)
from datexii.models.speed_management_type_enum_2 import (
    SpeedManagementTypeEnum2,
)
from datexii.models.transit_service_information_enum_2 import (
    TransitServiceInformationEnum2,
)
from datexii.models.vehicle_obstruction_type_enum_2 import (
    VehicleObstructionTypeEnum2,
)
from datexii.models.weather_related_road_condition_type_enum_2 import (
    WeatherRelatedRoadConditionTypeEnum2,
)
from datexii.models.winter_equipment_management_type_enum_2 import (
    WinterEquipmentManagementTypeEnum2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/situation"


@dataclass(kw_only=True)
class DetailedCauseType:
    abnormal_traffic_type: AbnormalTrafficTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "abnormalTrafficType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    accident_type: list[AccidentTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "accidentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    animal_presence_type: AnimalPresenceTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "animalPresenceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    authority_operation_type: AuthorityOperationTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "authorityOperationType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    construction_work_type: ConstructionWorkTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "constructionWorkType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    disturbance_activity_type: DisturbanceActivityTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "disturbanceActivityType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    driving_condition_type: DrivingConditionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "drivingConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    environmental_obstruction_type: (
        EnvironmentalObstructionTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "environmentalObstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    equipment_or_system_fault_type: EquipmentOrSystemFaultTypeEnum2 | None = (
        field(
            default=None,
            metadata={
                "name": "equipmentOrSystemFaultType",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/situation",
            },
        )
    )
    general_instruction_to_road_users_type: (
        GeneralInstructionToRoadUsersTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "generalInstructionToRoadUsersType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    general_network_management_type: (
        GeneralNetworkManagementTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "generalNetworkManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    infrastructure_damage_type: InfrastructureDamageTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "infrastructureDamageType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    non_weather_related_road_condition_type: list[
        NonWeatherRelatedRoadConditionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "nonWeatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    obstruction_type: list[ObstructionTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "obstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    poor_environment_type: list[PoorEnvironmentTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "poorEnvironmentType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    public_event_type: PublicEventTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "publicEventType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    rerouting_management_type: list[ReroutingManagementTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "reroutingManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    road_maintenance_type: list[RoadMaintenanceTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "roadMaintenanceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    road_operator_service_disruption_type: list[
        RoadOperatorServiceDisruptionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "roadOperatorServiceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    road_or_carriageway_or_lane_management_type: (
        RoadOrCarriagewayOrLaneManagementTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "roadOrCarriagewayOrLaneManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    roadside_assistance_type: RoadsideAssistanceTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "roadsideAssistanceType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    roadside_service_disruption_type: list[ServiceDisruptionTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "roadsideServiceDisruptionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    speed_management_type: SpeedManagementTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "speedManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    transit_service_information: TransitServiceInformationEnum2 | None = field(
        default=None,
        metadata={
            "name": "transitServiceInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    vehicle_obstruction_type: VehicleObstructionTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "vehicleObstructionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    weather_related_road_condition_type: list[
        WeatherRelatedRoadConditionTypeEnum2
    ] = field(
        default_factory=list,
        metadata={
            "name": "weatherRelatedRoadConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    winter_equipment_management_type: (
        WinterEquipmentManagementTypeEnum2 | None
    ) = field(
        default=None,
        metadata={
            "name": "winterEquipmentManagementType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
    detailed_cause_type_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_detailedCauseTypeExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/situation",
        },
    )
