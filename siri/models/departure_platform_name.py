from __future__ import annotations

from dataclasses import dataclass

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DeparturePlatformName(NaturalLanguageStringStructure):
    """
    Departure QUAY (bay or platform) name.

    Default taken from planned timetable.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
