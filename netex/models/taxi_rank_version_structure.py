from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .stop_place_version_structure import StopPlaceVersionStructure
from .taxi_stands_rel_structure import TaxiStandsRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiRankVersionStructure(StopPlaceVersionStructure):
    """
    Type for TAXI RANK.

    Attributes:
        maximum_standing_duration: Maximum time for a vehicle standing
            in the spot
        taxi_stands: Taxi stands in RANK. NB This is a work around as
            cannot get TAXI STAND to be a Substitution Group for a QUAY.
            +v1.2.2
    """

    class Meta:
        name = "TaxiRank_VersionStructure"

    maximum_standing_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumStandingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    taxi_stands: TaxiStandsRelStructure | None = field(
        default=None,
        metadata={
            "name": "taxiStands",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
