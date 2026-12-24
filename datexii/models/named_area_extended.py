from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class NamedAreaExtended:
    named_area_code: str = field(
        metadata={
            "name": "namedAreaCode",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
            "max_length": 8,
        }
    )
