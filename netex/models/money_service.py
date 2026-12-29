from __future__ import annotations

from dataclasses import dataclass, field

from .money_service_version_structure import MoneyServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MoneyService(MoneyServiceVersionStructure):
    """
    Specialisation of LOCAL SERVICE dedicated to money services.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
