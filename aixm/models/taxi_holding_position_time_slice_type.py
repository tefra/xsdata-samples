from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_holding_category_type import CodeHoldingCategoryType
from aixm.models.code_status_operations_type import CodeStatusOperationsType
from aixm.models.elevated_point_property_type import ElevatedPointPropertyType
from aixm.models.guidance_line_property_type import GuidanceLinePropertyType
from aixm.models.note_property_type import NotePropertyType
from aixm.models.runway_property_type import RunwayPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiHoldingPositionTimeSliceType(AbstractAixmtimeSliceType):
    landing_category: CodeHoldingCategoryType | None = field(
        default=None,
        metadata={
            "name": "landingCategory",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    status: CodeStatusOperationsType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    associated_guidance_line: GuidanceLinePropertyType | None = field(
        default=None,
        metadata={
            "name": "associatedGuidanceLine",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    protected_runway: list[RunwayPropertyType | None] = field(
        default_factory=list,
        metadata={
            "name": "protectedRunway",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    location: ElevatedPointPropertyType | None = field(
        default=None,
        metadata={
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
    extension: list[TaxiHoldingPositionTimeSliceType.Extension] = field(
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
