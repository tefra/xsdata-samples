from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ControlActionCode:
    """
    Identifier of CONTROL ACTION within a Participant.
    """

    class Meta:
        namespace = "http://www.siri.org.uk/siri"

    value: str = field()
