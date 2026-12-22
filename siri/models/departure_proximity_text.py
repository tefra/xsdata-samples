from __future__ import annotations

from dataclasses import dataclass

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DepartureProximityText(NaturalLanguageStringStructure):
    """
    Arbitrary text string to show to indicate the status of the departure
    of the vehicle, for example, “Boarding”, “GatesClosed”. (since SIRI
    2.0).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
