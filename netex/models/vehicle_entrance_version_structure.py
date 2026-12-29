from __future__ import annotations

from dataclasses import dataclass, field

from .site_entrance_version_structure import SiteEntranceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class VehicleEntranceVersionStructure(SiteEntranceVersionStructure):
    """
    Type for a VEHICLE ENTRANCE.

    Attributes:
        public: Whether private vehicles can use this entrance.
    """

    class Meta:
        name = "VehicleEntrance_VersionStructure"

    public: bool | None = field(
        default=None,
        metadata={
            "name": "Public",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
