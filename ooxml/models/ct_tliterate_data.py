from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.ct_tliterate_interval_percentage import (
    CtTliterateIntervalPercentage,
)
from ooxml.models.ct_tliterate_interval_time import CtTliterateIntervalTime
from ooxml.models.st_iterate_type import StIterateType

__NAMESPACE__ = "http://schemas.openxmlformats.org/presentationml/2006/main"


@dataclass(kw_only=True)
class CtTliterateData:
    class Meta:
        name = "CT_TLIterateData"

    tm_abs_or_tm_pct: (
        CtTliterateIntervalTime | CtTliterateIntervalPercentage
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "tmAbs",
                    "type": CtTliterateIntervalTime,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
                {
                    "name": "tmPct",
                    "type": CtTliterateIntervalPercentage,
                    "namespace": "http://schemas.openxmlformats.org/presentationml/2006/main",
                },
            ),
        }
    )
    type_value: StIterateType = field(
        default=StIterateType.EL,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    backwards: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
    )
