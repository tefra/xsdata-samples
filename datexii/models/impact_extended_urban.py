from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.classified_delay import ClassifiedDelay

__NAMESPACE__ = "http://datex2.eu/schema/3/urbanExtensions"


@dataclass(kw_only=True)
class ImpactExtendedUrban:
    classified_delay: list[ClassifiedDelay] = field(
        default_factory=list,
        metadata={
            "name": "classifiedDelay",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/urbanExtensions",
        },
    )
