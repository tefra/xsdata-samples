from __future__ import annotations

from dataclasses import dataclass

from .medium_access_device_version_structure import (
    MediumAccessDeviceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class EmvCardVersionStructure(MediumAccessDeviceVersionStructure):
    """
    Type for EMV CARD restricts id.
    """

    class Meta:
        name = "EmvCard_VersionStructure"
