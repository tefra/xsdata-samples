from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from npo.models.workflow_enum_type import WorkflowEnumType

__NAMESPACE__ = "urn:vpro:shared:2009"


@dataclass(kw_only=True)
class PublishableObjectType:
    class Meta:
        name = "publishableObjectType"

    urn: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    publish_start: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishStart",
            "type": "Attribute",
        },
    )
    publish_stop: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishStop",
            "type": "Attribute",
        },
    )
    publish_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "publishDate",
            "type": "Attribute",
        },
    )
    creation_date: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "creationDate",
            "type": "Attribute",
        },
    )
    last_modified: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "lastModified",
            "type": "Attribute",
        },
    )
    workflow: WorkflowEnumType | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
