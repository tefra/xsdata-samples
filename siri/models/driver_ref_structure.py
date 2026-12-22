from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class DriverRefStructure:
    """
    Reference to a DRIVER.
    """

    value: str = field()
