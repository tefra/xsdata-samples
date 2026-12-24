from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from npo.models.image_type_enum import ImageTypeEnum
from npo.models.license_enum import LicenseEnum
from npo.models.owner_type_enum import OwnerTypeEnum
from npo.models.workflow_enum_type import WorkflowEnumType

__NAMESPACE__ = "urn:vpro:shared:2009"


@dataclass(kw_only=True)
class ImageType1:
    class Meta:
        name = "imageType"

    title: str = field(
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        }
    )
    description: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    image_uri: str | None = field(
        default=None,
        metadata={
            "name": "imageUri",
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    offset: XmlDuration | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    height: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    width: int | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    credits: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    source: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
            "doc": "Where this image was found. In words. E.g. 'ANP'",
        },
    )
    source_name: str | None = field(
        default=None,
        metadata={
            "name": "sourceName",
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
            "doc": "Where this image was found. As an URL.",
        },
    )
    license: LicenseEnum | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    crid: list[str] = field(
        default_factory=list,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    date: str | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "urn:vpro:shared:2009",
        },
    )
    type_value: ImageTypeEnum | None = field(
        default=None,
        metadata={
            "name": "type",
            "type": "Attribute",
        },
    )
    owner: OwnerTypeEnum = field(
        metadata={
            "type": "Attribute",
        }
    )
    highlighted: bool = field(
        default=False,
        metadata={
            "type": "Attribute",
        },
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
