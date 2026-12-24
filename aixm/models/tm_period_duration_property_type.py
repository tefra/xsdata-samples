from __future__ import annotations

from dataclasses import dataclass, field

from aixm.models.nil_reason_enumeration_value import NilReasonEnumerationValue
from aixm.models.tm_period_duration import TmPeriodDuration

__NAMESPACE__ = "http://www.isotc211.org/2005/gts"


@dataclass(kw_only=True)
class TmPeriodDurationPropertyType:
    class Meta:
        name = "TM_PeriodDuration_PropertyType"

    tm_period_duration: TmPeriodDuration | None = field(
        default=None,
        metadata={
            "name": "TM_PeriodDuration",
            "type": "Element",
            "namespace": "http://www.isotc211.org/2005/gts",
        },
    )
    nil_reason: str | NilReasonEnumerationValue | None = field(
        default=None,
        metadata={
            "name": "nilReason",
            "type": "Attribute",
            "namespace": "http://www.isotc211.org/2005/gco",
            "pattern": r"other:\w{2,}",
        },
    )
