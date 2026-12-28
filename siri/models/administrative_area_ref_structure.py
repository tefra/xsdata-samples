from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class AdministrativeAreaRefStructure:
    """
    Type for a reference to an ADMINISTRATIVE ZONE.
    """

    value: str = field(
        metadata={
            "pattern": r"^(?:[0-9]{3})$",
        }
    )
