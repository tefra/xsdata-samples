from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.image_structure import ImageStructure
from siri.models.link_content_enumeration import LinkContentEnumeration
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class InfoLinkStructure2:
    """
    Type for a general hyperlink.

    :ivar uri: URI for link.
    :ivar label: Label for Link. (Unbounded since SIRI 2.0)
    :ivar image: Image to use when presenting hyperlink.
    :ivar link_content: Categorisation of link content.
    """

    class Meta:
        name = "InfoLinkStructure"

    uri: str = field(
        metadata={
            "name": "Uri",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    label: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Label",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    image: ImageStructure | None = field(
        default=None,
        metadata={
            "name": "Image",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    link_content: LinkContentEnumeration | None = field(
        default=None,
        metadata={
            "name": "LinkContent",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
