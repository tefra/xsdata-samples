from __future__ import annotations

from dataclasses import dataclass

from .entity_in_version_structure import DataManagedObjectStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MediumAccessDeviceDummy(DataManagedObjectStructure):
    """
    A component (mobile phone, smart card, etc) with the necessary
    facilities (hardware and software) to host a MEDIUM APPLICATION
    INSTANCE and communicate with a control device. +v1.2.2.
    """

    class Meta:
        name = "MediumAccessDevice_Dummy"
        namespace = "http://www.netex.org.uk/netex"
