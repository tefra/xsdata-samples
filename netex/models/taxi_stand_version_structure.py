from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .quay_version_structure import QuayVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TaxiStandVersionStructure(QuayVersionStructure):
    """
    Type for TAXI STAND.

    Attributes:
        maximum_standing_duration: Maximum time for a vehicle standing
            in the spot
    """

    class Meta:
        name = "TaxiStand_VersionStructure"

    maximum_standing_duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "MaximumStandingDuration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
