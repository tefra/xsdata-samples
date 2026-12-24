from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

__NAMESPACE__ = "urn:vpro:api:2013"


@dataclass(kw_only=True)
class PublicationReasonType:
    class Meta:
        name = "publicationReasonType"

    value: str = field()
    publish_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishDate",
            "type": "Attribute",
        },
    )
