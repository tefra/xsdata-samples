from __future__ import annotations

from dataclasses import dataclass

from .projection_ref_structure import ProjectionRefStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ProjectionRef(ProjectionRefStructure):
    """
    Reference to a PROJECTION.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"
