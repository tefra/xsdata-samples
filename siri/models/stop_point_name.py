from __future__ import annotations

from dataclasses import dataclass

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointName(NaturalLanguageStringStructure):
    """
    Name of SCHEDULED STOP POINT.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
