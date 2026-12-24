from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.extension_type import ExtensionType
from datexii.models.fuzzy_time_enum_2 import FuzzyTimeEnum2

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class FuzzyPeriod:
    begin_or_duration: FuzzyTimeEnum2 | None = field(
        default=None,
        metadata={
            "name": "beginOrDuration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    end_or_duration: FuzzyTimeEnum2 | None = field(
        default=None,
        metadata={
            "name": "endOrDuration",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
    fuzzy_period_extension: ExtensionType | None = field(
        default=None,
        metadata={
            "name": "_fuzzyPeriodExtension",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
