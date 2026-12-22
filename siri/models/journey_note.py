from __future__ import annotations

from dataclasses import dataclass

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class JourneyNote(NaturalLanguageStringStructure):
    """
    Additional descriptive text associated with journey.

    Inherited property.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
