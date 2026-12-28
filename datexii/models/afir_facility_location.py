from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.address import Address
from datexii.models.nuts_area import NutsArea

__NAMESPACE__ = "http://datex2.eu/schema/3/afirFacilities"


@dataclass(kw_only=True)
class AfirFacilityLocation:
    time_zone: str | None = field(
        default=None,
        metadata={
            "name": "timeZone",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
            "max_length": 1024,
            "pattern": r"^(?:[-+][0-9][0-9]:[0-9][0-9]|Z)$",
        },
    )
    address: Address | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
    nuts_area: list[NutsArea] = field(
        default_factory=list,
        metadata={
            "name": "nutsArea",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/afirFacilities",
        },
    )
