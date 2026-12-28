from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.address import Address

__NAMESPACE__ = "http://datex2.eu/schema/3/locationExtension"


@dataclass(kw_only=True)
class FacilityLocation:
    time_zone: str | None = field(
        default=None,
        metadata={
            "name": "timeZone",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
            "max_length": 1024,
            "pattern": r"^(?:[-+][0-9][0-9]:[0-9][0-9]|Z)$",
        },
    )
    address: Address | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/locationExtension",
        },
    )
