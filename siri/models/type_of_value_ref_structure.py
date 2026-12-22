from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TypeOfValueRefStructure:
    """
    Type for reference to a TYPE OF VALUE. (since SIRI 2.1).
    """

    value: str = field()
