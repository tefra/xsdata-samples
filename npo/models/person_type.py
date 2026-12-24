from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.gtaa_status_type import GtaaStatusType
from npo.models.role_type import RoleType

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class PersonType:
    class Meta:
        name = "personType"

    given_name: str = field(
        metadata={
            "name": "givenName",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        }
    )
    family_name: str = field(
        metadata={
            "name": "familyName",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        }
    )
    role: RoleType = field(
        metadata={
            "type": "Attribute",
        }
    )
    gtaa_uri: str | None = field(
        default=None,
        metadata={
            "name": "gtaaUri",
            "type": "Attribute",
        },
    )
    gtaa_status: GtaaStatusType | None = field(
        default=None,
        metadata={
            "name": "gtaaStatus",
            "type": "Attribute",
        },
    )
    external_id: str | None = field(
        default=None,
        metadata={
            "name": "externalId",
            "type": "Attribute",
            "doc": "Contains the id of this person in some exernalt system.",
        },
    )
