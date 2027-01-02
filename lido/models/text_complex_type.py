from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.lang_value import LangValue

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class TextComplexType:
    """
    Defines simple text with encodinganalog and label attribute.
    """

    class Meta:
        name = "textComplexType"

    value: str = field()
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    encodinganalog: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
    label: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.lido-schema.org",
        },
    )
