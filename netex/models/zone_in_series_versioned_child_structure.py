from __future__ import annotations

from dataclasses import dataclass, field

from .entity_in_version_structure import VersionedChildStructure
from .fare_zone_ref import FareZoneRef
from .tariff_zone_ref import TariffZoneRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneInSeriesVersionedChildStructure(VersionedChildStructure):
    """
    Type for a ZONE IN SERIES.

    Attributes:
        tariff_zone_ref_dummy:
        interchange_allowed: Whether interchange is allowed in a zone.
        order: -v2.0
    """

    class Meta:
        name = "ZoneInSeries_VersionedChildStructure"

    tariff_zone_ref_dummy: FareZoneRef | TariffZoneRef = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FareZoneRef",
                    "type": FareZoneRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TariffZoneRef",
                    "type": TariffZoneRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    interchange_allowed: bool | None = field(
        default=None,
        metadata={
            "name": "InterchangeAllowed",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "true",
        },
    )
    order: int | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
