from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from .fare_unit_version_structure import FareUnitVersionStructure
from .time_unit_prices_rel_structure import TimeUnitPricesRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TimeUnitVersionStructure(FareUnitVersionStructure):
    """
    Type for TIME UNIT.

    Attributes:
        type_value: Name of Class associated with unit, e.g. gDay,
            gTime, etc.
        duration: Duration of Unit, eg P1D, P1S, etc.
        prices: PRICEs of TIME UNIT.
    """

    class Meta:
        name = "TimeUnit_VersionStructure"

    type_value: str | None = field(
        default=None,
        metadata={
            "name": "Type",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    duration: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "Duration",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: TimeUnitPricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
