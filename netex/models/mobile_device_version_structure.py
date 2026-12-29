from __future__ import annotations

from dataclasses import dataclass

from .medium_access_device_version_structure import (
    MediumAccessDeviceVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobileDeviceVersionStructure(MediumAccessDeviceVersionStructure):
    """
    Type for MOBILE DEVICE restricts id.
    """

    class Meta:
        name = "MobileDevice_VersionStructure"
