from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.abstract_aixmtime_slice_type import AbstractAixmtimeSliceType
from aixm.models.code_marking_condition_type import CodeMarkingConditionType
from aixm.models.code_taxiway_section_type import CodeTaxiwaySectionType
from aixm.models.code_yes_no_type import CodeYesNoType
from aixm.models.marking_element_property_type import (
    MarkingElementPropertyType,
)
from aixm.models.note_property_type import NotePropertyType
from aixm.models.taxiway_element_property_type import (
    TaxiwayElementPropertyType,
)
from aixm.models.taxiway_property_type import TaxiwayPropertyType

__NAMESPACE__ = "http://www.aixm.aero/schema/5.1.1"


@dataclass(kw_only=True)
class TaxiwayMarkingTimeSliceType(AbstractAixmtimeSliceType):
    marking_icaostandard: CodeYesNoType | None = field(
        default=None,
        metadata={
            "name": "markingICAOStandard",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    condition: CodeMarkingConditionType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    element: list[MarkingElementPropertyType | None] = field(
        default_factory=list,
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
    marking_location: CodeTaxiwaySectionType | None = field(
        default=None,
        metadata={
            "name": "markingLocation",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marked_taxiway: TaxiwayPropertyType | None = field(
        default=None,
        metadata={
            "name": "markedTaxiway",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    marked_element: TaxiwayElementPropertyType | None = field(
        default=None,
        metadata={
            "name": "markedElement",
            "type": "Element",
            "namespace": "http://www.aixm.aero/schema/5.1.1",
            "nillable": True,
        },
    )
    extension: list[TaxiwayMarkingTimeSliceType.Extension] = field(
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
