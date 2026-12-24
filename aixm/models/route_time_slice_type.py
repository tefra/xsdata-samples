from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_flight_rule_type import CodeFlightRuleType
from aixm.models.code_military_status_type import CodeMilitaryStatusType
from aixm.models.code_military_training_type import CodeMilitaryTrainingType
from aixm.models.code_route_designator_letter_type import (
    CodeRouteDesignatorLetterType,
)
from aixm.models.code_route_designator_prefix_type import (
    CodeRouteDesignatorPrefixType,
)
from aixm.models.code_route_origin_type import CodeRouteOriginType
from aixm.models.code_route_type import CodeRouteType
from aixm.models.code_upper_alpha_type import CodeUpperAlphaType
from aixm.models.no_number_type import NoNumberType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.organisation_authority_property_type import (
    OrganisationAuthorityPropertyType,
)
from aixm.models.text_designator_type import TextDesignatorType
from aixm.models.text_name_type import TextNameType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class RouteTimeSliceType(AbstractAixmtimeSliceType):
    designator_prefix: CodeRouteDesignatorPrefixType | None = field(
        default=None,
        metadata={
            "name": "designatorPrefix",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_second_letter: CodeRouteDesignatorLetterType | None = field(
        default=None,
        metadata={
            "name": "designatorSecondLetter",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    designator_number: NoNumberType | None = field(
        default=None,
        metadata={
            "name": "designatorNumber",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    multiple_identifier: CodeUpperAlphaType | None = field(
        default=None,
        metadata={
            "name": "multipleIdentifier",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location_designator: TextDesignatorType | None = field(
        default=None,
        metadata={
            "name": "locationDesignator",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    name: TextNameType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    type_value: CodeRouteType | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    flight_rule: CodeFlightRuleType | None = field(
        default=None,
        metadata={
            "name": "flightRule",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    international_use: CodeRouteOriginType | None = field(
        default=None,
        metadata={
            "name": "internationalUse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    military_use: CodeMilitaryStatusType | None = field(
        default=None,
        metadata={
            "name": "militaryUse",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    military_training_type: CodeMilitaryTrainingType | None = field(
        default=None,
        metadata={
            "name": "militaryTrainingType",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    user_organisation: OrganisationAuthorityPropertyType | None = field(
        default=None,
        metadata={
            "name": "userOrganisation",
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
    extension: list[RouteTimeSliceType.Extension] = field(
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
