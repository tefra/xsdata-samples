from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.lang_value import LangValue

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class LocalizedStringType:
    lang: str | LangValue = field(
        default="en-US",
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
    charset: object = field(
        default="UTF-8",
        metadata={
            "type": "Attribute",
        },
    )
    value: str = field(
        metadata={
            "type": "Attribute",
            "max_length": 1024,
        }
    )
