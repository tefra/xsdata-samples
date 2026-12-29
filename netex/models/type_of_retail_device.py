from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_retail_device_version_structure import (
    TypeOfRetailDeviceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfRetailDevice(TypeOfRetailDeviceVersionStructure):
    """
    A classification of RETAIL DEVICEs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
