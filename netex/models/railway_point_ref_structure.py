from __future__ import annotations

from dataclasses import dataclass

from .infrastructure_point_ref_structure import InfrastructurePointRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RailwayPointRefStructure(InfrastructurePointRefStructure):
    """
    Type for Reference to a RAILWAY POINT.
    """
