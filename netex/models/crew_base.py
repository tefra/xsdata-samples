from __future__ import annotations

from dataclasses import dataclass, field

from .crew_base_version_structure import CrewBaseVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CrewBase(CrewBaseVersionStructure):
    """
    A place where operating EMPLOYEEs (e.g. drivers) report on and register
    their worK.

    Attributes:
        id: Identifier of a CREW BASE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
