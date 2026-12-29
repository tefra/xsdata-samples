from __future__ import annotations

from dataclasses import dataclass

from .site_entrance_version_structure import SiteEntranceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PointOfInterestVehicleEntranceVersionStructure(
    SiteEntranceVersionStructure
):
    """
    Type for a POINT OF INTEREST VEHICLE ENTRANCE.
    """

    class Meta:
        name = "PointOfInterestVehicleEntrance_VersionStructure"
