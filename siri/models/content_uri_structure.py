from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.content_type_enumeration import ContentTypeEnumeration
from siri.models.lang_value import LangValue

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ContentUriStructure:
    """
    Details further the type of content that the link points to. +v2.3.

    :ivar value:
    :ivar content_type: Specifies the media type of the resource that
        the link points to.
    :ivar lang: If the content of the resource is in a single language,
        specifies which one. There should be only one instantiation of a
        any given combination between contentType and lang (i.e., only
        one content for a plain text in English, one content for plain
        text in French, one for plain text in German, etc.)
    :ivar label: Gives additional information on the resource that the
        link points to (e.g., recorded message, image, video, etc.).
    """

    value: str = field()
    content_type: ContentTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "contentType",
            "type": "Attribute",
        },
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
