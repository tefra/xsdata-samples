from __future__ import annotations

from dataclasses import dataclass, field

from crossref.models.xlink.type_type import TypeType
from crossref.models.xml.lang_value import LangValue

__NAMESPACE__ = "http://www.w3.org/1999/xlink"


@dataclass(kw_only=True)
class TitleEltType:
    """
    Attributes:
        type_value:
        lang: xml:lang is not required, but provides much of the
            motivation for title elements in addition to attributes, and
            so is provided here for convenience.
        content:
    """

    class Meta:
        name = "titleEltType"

    type_value: TypeType = field(
        init=False,
        default=TypeType.TITLE,
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://www.w3.org/1999/xlink",
            "required": True,
        },
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    content: list[object] = field(
        default_factory=list,
        metadata={
            "type": "Wildcard",
            "namespace": "##any",
            "mixed": True,
        },
    )
