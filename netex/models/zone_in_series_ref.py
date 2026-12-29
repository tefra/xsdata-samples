from __future__ import annotations

from dataclasses import dataclass

from .zone_in_series_ref_structure import ZoneInSeriesRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ZoneInSeriesRef(ZoneInSeriesRefStructure):
    """
    Reference to a ZONE IN SERIES.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
