from __future__ import annotations

from dataclasses import dataclass

from .mobility_service_version_structure import MobilityServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MobilityService(MobilityServiceVersionStructure):
    """
    A named service available over a widespread area, for example car
    pooling, rental, etc.

    The service may be accessible at designated SITES it for which it can
    be considered as a n additional form of immaterial EQUIPMENT. +v1.2.2.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
