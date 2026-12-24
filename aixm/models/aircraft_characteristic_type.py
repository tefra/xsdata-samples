from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmobject_type import AbstractAixmobjectType
from aixm.models.code_aircraft_category_type import CodeAircraftCategoryType
from aixm.models.code_aircraft_engine_number_type import (
    CodeAircraftEngineNumberType,
)
from aixm.models.code_aircraft_engine_type import CodeAircraftEngineType
from aixm.models.code_aircraft_icaotype import CodeAircraftIcaotype
from aixm.models.code_aircraft_type import CodeAircraftType
from aixm.models.code_aircraft_wingspan_class_type import (
    CodeAircraftWingspanClassType,
)
from aixm.models.code_communication_mode_type import CodeCommunicationModeType
from aixm.models.code_equipment_anti_collision_type import (
    CodeEquipmentAntiCollisionType,
)
from aixm.models.code_navigation_equipment_type import (
    CodeNavigationEquipmentType,
)
from aixm.models.code_navigation_specification_type import (
    CodeNavigationSpecificationType,
)
from aixm.models.code_rvsmtype import CodeRvsmtype
from aixm.models.code_transponder_type import CodeTransponderType
from aixm.models.code_value_interpretation_type import (
    CodeValueInterpretationType,
)
from aixm.models.code_wake_turbulence_type import CodeWakeTurbulenceType
from aixm.models.no_number_type import NoNumberType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.val_distance_type import ValDistanceType
from aixm.models.val_speed_type import ValSpeedType
from aixm.models.val_weight_type import ValWeightType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class AircraftCharacteristicType(AbstractAixmobjectType):
    type_value: CodeAircraftType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    engine: CodeAircraftEngineType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    number_engine: CodeAircraftEngineNumberType | None = field(
        default=None,
        metadata={
            "name": "numberEngine",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_aircraft_icao: CodeAircraftIcaotype | None = field(
        default=None,
        metadata={
            "name": "typeAircraftICAO",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aircraft_landing_category: CodeAircraftCategoryType | None = field(
        default=None,
        metadata={
            "name": "aircraftLandingCategory",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    wing_span: ValDistanceType | None = field(
        default=None,
        metadata={
            "name": "wingSpan",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    wing_span_interpretation: CodeValueInterpretationType | None = field(
        default=None,
        metadata={
            "name": "wingSpanInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    class_wing_span: CodeAircraftWingspanClassType | None = field(
        default=None,
        metadata={
            "name": "classWingSpan",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    weight: ValWeightType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    weight_interpretation: CodeValueInterpretationType | None = field(
        default=None,
        metadata={
            "name": "weightInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    passengers: NoNumberType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    passengers_interpretation: CodeValueInterpretationType | None = field(
        default=None,
        metadata={
            "name": "passengersInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed: ValSpeedType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    speed_interpretation: CodeValueInterpretationType | None = field(
        default=None,
        metadata={
            "name": "speedInterpretation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    wake_turbulence: CodeWakeTurbulenceType | None = field(
        default=None,
        metadata={
            "name": "wakeTurbulence",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    navigation_equipment: CodeNavigationEquipmentType | None = field(
        default=None,
        metadata={
            "name": "navigationEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    navigation_specification: CodeNavigationSpecificationType | None = field(
        default=None,
        metadata={
            "name": "navigationSpecification",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    vertical_separation_capability: CodeRvsmtype | None = field(
        default=None,
        metadata={
            "name": "verticalSeparationCapability",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    anti_collision_and_separation_equipment: (
        CodeEquipmentAntiCollisionType | None
    ) = field(
        default=None,
        metadata={
            "name": "antiCollisionAndSeparationEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    communication_equipment: CodeCommunicationModeType | None = field(
        default=None,
        metadata={
            "name": "communicationEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    surveillance_equipment: CodeTransponderType | None = field(
        default=None,
        metadata={
            "name": "surveillanceEquipment",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    annotation: list[NotePropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[AircraftCharacteristicType.Extension] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        },
    )

    @dataclass(kw_only=True)
    class Extension:
        owns: bool = field(
            default=False,
            metadata={
                "type": "Attribute",
            },
        )
