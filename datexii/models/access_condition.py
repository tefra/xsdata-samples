from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.access_condition_type_enum_2 import (
    AccessConditionTypeEnum2,
)
from datexii.models.condition_1 import Condition1
from datexii.models.extension_type import ExtensionType
from datexii.models.location_reference import LocationReference
from datexii.models.multilingual_string import MultilingualString

__NAMESPACE__ = "http://datex2.eu/schema/3/trafficRegulation"


@dataclass(kw_only=True)
class AccessCondition(Condition1):
    access_condition_type: list[AccessConditionTypeEnum2] = field(
        default_factory=list,
        metadata={
            "name": "accessConditionType",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
            "min_occurs": 1,
        },
    )
    other_access_restriction: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "otherAccessRestriction",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    applicable_location: LocationReference | None = field(
        default=None,
        metadata={
            "name": "applicableLocation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
    access_condition_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_accessConditionExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/trafficRegulation",
        },
    )
