from __future__ import annotations

from dataclasses import dataclass, field

from npo.models.link_type_enum import LinkTypeEnum

__NAMESPACE__ = "urn:vpro:pages:2013"


@dataclass(kw_only=True)
class ReferralType:
    class Meta:
        name = "referralType"

    value: str = field()
    referrer: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    type_value: LinkTypeEnum | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
