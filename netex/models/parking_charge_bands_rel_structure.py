from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .containment_aggregation_structure import ContainmentAggregationStructure
from .parking_charge_band_ref import ParkingChargeBandRef
from .priceable_object_version_structure import ParkingChargeBand

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ParkingChargeBandsRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of PARKING TARIFF CHARGE BANDs.
    """

    class Meta:
        name = "parkingChargeBands_RelStructure"

    parking_charge_band_ref_or_parking_charge_band: Sequence[
        ParkingChargeBandRef | ParkingChargeBand
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ParkingChargeBandRef",
                    "type": ParkingChargeBandRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ParkingChargeBand",
                    "type": ParkingChargeBand,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
