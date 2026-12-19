from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class PortalRestrictionType:
    class Meta:
        name = "portalRestrictionType"

    value: str = field()
    portal_id: str | None = field(
        default=None,
        metadata={
            "name": "portalId",
            "type": "Attribute",
        },
    )
    start: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    stop: XmlDateTime | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
