from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class SituationSimpleRefStructure:
    """
    Type for reference to a SITUATION.

    Includes the Participant identifier and version components of the
    identifier.
    """

    value: str = field()
