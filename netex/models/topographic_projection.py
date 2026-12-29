from __future__ import annotations

from dataclasses import dataclass

from .topographic_projection_version_structure import (
    TopographicProjectionVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TopographicProjection(TopographicProjectionVersionStructure):
    """
    TOPOGRAPHICAL PROJECTION allows any ZONE to be directly mapped to a
    TOPOGRAPHICAL PLACE, e.g. a TARIFF ZONE, ADMINISTRATIVE ZONE can be
    stated as having the same bounds as another zone. +v1.1.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
