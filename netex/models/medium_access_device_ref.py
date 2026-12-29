from __future__ import annotations

from dataclasses import dataclass

from .medium_access_device_ref_structure import MediumAccessDeviceRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumAccessDeviceRef(MediumAccessDeviceRefStructure):
    """
    Reference to a MEDIUM ACCESS DEVICE. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
