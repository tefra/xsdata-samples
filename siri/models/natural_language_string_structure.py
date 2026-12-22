from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.lang_value import LangValue

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NaturalLanguageStringStructure:
    """
    Type for a string in a specified language.
    """

    value: str = field(
        metadata={
            "min_length": 1,
        }
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
