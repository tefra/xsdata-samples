from __future__ import annotations

from dataclasses import dataclass

from .vehicle_meeting_link_ref_structure import VehicleMeetingLinkRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnwardVehicleMeetingLinkRef(VehicleMeetingLinkRefStructure):
    """
    Reference to a n Onward VEHICLE MEETING LINK. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
