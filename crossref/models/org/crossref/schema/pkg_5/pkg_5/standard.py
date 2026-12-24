from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.org.crossref.schema.pkg_5.pkg_5.component_list import (
    ComponentList,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.content_item import (
    ContentItem,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.publication_type_atts_publication_type import (
    PublicationTypeAttsPublicationType,
)
from crossref.models.org.crossref.schema.pkg_5.pkg_5.standard_metadata import (
    StandardMetadata,
)

__NAMESPACE__ = "http://www.crossref.org/schema/5.5.0"


@dataclass(kw_only=True)
class Standard:
    """
    standard is the top level element for deposit of metadata about
    standards developed by Standards Development Organizations (SDOs) or
    Consortia.
    """

    class Meta:
        name = "standard"
        namespace = "http://www.crossref.org/schema/5.5.0"

    standard_metadata: StandardMetadata | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    content_item: list[ContentItem] = field(
        default_factory=list,
        metadata={
            "type": "Element",
        },
    )
    component_list: ComponentList | None = field(
        default=None,
        metadata={
            "type": "Element",
        },
    )
    publication_type: PublicationTypeAttsPublicationType = field(
        default=PublicationTypeAttsPublicationType.FULL_TEXT,
        metadata={
            "type": "Attribute",
        },
    )
