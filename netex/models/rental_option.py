from __future__ import annotations

from dataclasses import dataclass, field

from .rental_option_version_structure import RentalOptionVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RentalOption(RentalOptionVersionStructure):
    """
    Parameters relating to paying by RentalOption for a product. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
