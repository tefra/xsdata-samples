from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = (
    "http://generali.com/enterprise-services/core/gbo/common/core-types/v1"
)


@dataclass(kw_only=True)
class TextType:
    """
    - UniqueID: UNDT000010
    - Acronym: CCT
    - DictionaryEntryName: Text. Type
    - Version: 2.01
    - Definition: A character string (i.e. a finite set of characters)
      generally in the form of words of a language.
    - PrimaryRepresentationTerm: Text
    - PrimitiveType: string
    """

    value: str = field()
    language_id: str | None = field(
        default=None,
        metadata={
            "name": "languageID",
            "type": "Attribute",
            "doc": (
                "- Name: Language. Identifier\n- Definition: The identifier of"
                " the language used in the content component.\n- "
                "PrimitiveType: string"
            ),
        },
    )
    language_locale_id: str | None = field(
        default=None,
        metadata={
            "name": "languageLocaleID",
            "type": "Attribute",
            "doc": (
                "- Name: Language Locale. Identifier\n- Definition: The "
                "identification of the locale of the language.\n- "
                "PrimitiveType: string"
            ),
        },
    )
