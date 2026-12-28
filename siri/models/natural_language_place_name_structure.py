from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.lang_value import LangValue

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class NaturalLanguagePlaceNameStructure:
    """
    @lang.

    ISO language code (default is 'en') A string containing a phrase in a
    natural language name that requires at least one character of text and
    forbids certain reserved characters.
    """

    value: str = field(
        metadata={
            "min_length": 1,
            "pattern": r"^(?:[^,\[\]\{\}\?$%\^=@#;:]+)$",
        }
    )
    lang: str | LangValue | None = field(
        default=None,
        metadata={
            "type": "Attribute",
            "namespace": "http://www.w3.org/XML/1998/namespace",
        },
    )
