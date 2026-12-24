from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/facilities"


class OrganisationTypeEnum1(StrEnum):
    PUBLIC_SECTOR = "publicSector"
    PRIVATE_SECTOR = "privateSector"
    EXTENDED = "_extended"
