from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.geo_role_type import GeoRoleType
from npo.models.match import Match
from npo.models.owner_type_enum import OwnerTypeEnum

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class GeoLocationSearchType:
    class Meta:
        name = "geoLocationSearchType"

    value: str | None = field(
        metadata={
            "nillable": True,
        }
    )
    owner: OwnerTypeEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    role: GeoRoleType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    gtaa_uri: str | None = field(
        default=None,
        metadata={
            "name": "gtaaUri",
            "type": "Attribute",
        },
    )
    match: Match | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
