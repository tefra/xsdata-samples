from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from npo.models.av_attributes_type import AvAttributesType
from npo.models.location_type_enum import LocationTypeEnum
from npo.models.owner_type_enum import OwnerTypeEnum
from npo.models.platform_type_enum import PlatformTypeEnum
from npo.models.workflow_enum_type import WorkflowEnumType

__NAMESPACE__ = "urn:vpro:media:2009"


@dataclass(kw_only=True)
class LocationType:
    class Meta:
        name = "locationType"

    program_url: str = field(
        metadata={
            "name": "programUrl",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        }
    )
    av_attributes: AvAttributesType | None = field(
        default=None,
        metadata={
            "name": "avAttributes",
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    subtitles: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    offset: XmlDuration | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    duration: XmlDuration | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:media:2009",
        },
    )
    type_value: LocationTypeEnum | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    platform: PlatformTypeEnum | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    owner: OwnerTypeEnum = field(
        metadata={
            "type": "Attribute",
        }
    )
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
