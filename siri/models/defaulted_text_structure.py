from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DefaultedTextStructure(NaturalLanguageStringStructure):
    """
    Type for a text that may be overridden.

    :ivar overridden: Whether the text value has been overridden from
        the generated default. Default is 'true'.
    """

    overridden: bool = field(
        default=True,
        metadata={
            "type": "Attribute",
        },
    )
