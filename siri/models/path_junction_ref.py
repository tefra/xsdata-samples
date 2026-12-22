from __future__ import annotations

from dataclasses import dataclass

from siri.models.path_junction_ref_structure import PathJunctionRefStructure

__NAMESPACE__ = "http://www.ifopt.org.uk/ifopt"


@dataclass(kw_only=True)
class PathJunctionRef(PathJunctionRefStructure):
    """
    Reference to a PATH JUNCTION.
    """

    class Meta:
        namespace = "http://www.ifopt.org.uk/ifopt"
