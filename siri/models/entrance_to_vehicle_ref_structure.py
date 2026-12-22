from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class EntranceToVehicleRefStructure:
    """
    Type for reference to an ENTRANCE TO VEHICLE. (since SIRI 2.1).
    """

    value: str = field()
