from __future__ import annotations

from dataclasses import dataclass

from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ReasonForRemoval(NaturalLanguageStringStructure):
    """
    The data producer must provide a reason, e.g. type of error and
    description, in case he wants to silently remove (instead of cancel) a
    journey or an interchange from the plan. (since SIRI 2.1).
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"
