from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmproperty_type import AbstractAixmpropertyType
from aixm.models.abstract_properties_with_schedule_type import (
    AbstractPropertiesWithScheduleType,
)
from aixm.models.aircraft_characteristic_property_type import (
    AircraftCharacteristicPropertyType,
)
from aixm.models.code_logical_operator_type import CodeLogicalOperatorType
from aixm.models.flight_characteristic_property_type import (
    FlightCharacteristicPropertyType,
)
from aixm.models.meteorology_property_type import MeteorologyPropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.timesheet_property_type import TimesheetPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ConditionCombinationType(AbstractPropertiesWithScheduleType):
    time_interval: list[TimesheetPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "timeInterval",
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
    special_date_authority: list[OrganisationAuthorityPropertyType | None] = (
        field(
            default_factory=list,
            metadata={
                "name": "specialDateAuthority",
                "type": "Element",
                "namespace": "http://www.aixm.aero/schema/5.1.1",
                "nillable": True,
            },
        )
    )
    logical_operator: CodeLogicalOperatorType | None = field(
        default=None,
        metadata={
            "name": "logicalOperator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    weather: list[MeteorologyPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    aircraft: list[AircraftCharacteristicPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    flight: list[FlightCharacteristicPropertyType | None] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    sub_condition: list[ConditionCombinationPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "subCondition",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[ConditionCombinationType.Extension] = field(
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


@dataclass(kw_only=True)
class ConditionCombination(ConditionCombinationType):
    class Meta:
        namespace = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class ConditionCombinationPropertyType(AbstractAixmpropertyType):
    condition_combination: ConditionCombination | None = field(
        metadata={
            "name": "ConditionCombination",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
        }
    )
