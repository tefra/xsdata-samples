from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.named_area_abstract import NamedAreaabstract
from datexii.models.public_event_type_enum_2 import PublicEventTypeEnum2
from datexii.models.special_day_type_enum_2 import SpecialDayTypeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/common"


@dataclass(kw_only=True)
class SpecialDay:
    intersect_with_applicable_days: bool = field(
        metadata={
            "name": "intersectWithApplicableDays",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    special_day_type: SpecialDayTypeEnum2 = field(
        metadata={
            "name": "specialDayType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        }
    )
    public_event: PublicEventTypeEnum2 | None = field(
        default=None,
        metadata={
            "name": "publicEvent",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    named_area: list[NamedAreaabstract] = field(
        default_factory=list,
        metadata={
            "name": "namedArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
    special_day_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_specialDayExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/common",
        },
    )
