from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.fuzzy_period import FuzzyPeriod

__NAMESPACE__ = "http://datex2.eu/schema/3/commonExtension"


@dataclass(kw_only=True)
class PeriodExtended:
    fuzzy_period: list[FuzzyPeriod] = field(
        default_factory=list,
        metadata={
            "name": "fuzzyPeriod",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/commonExtension",
        },
    )
