from __future__ import annotations

from dataclasses import dataclass

from .point_version_structure import PointVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ActivationPointDummy(PointVersionStructure):
    """
    A POINT where a control process is activated when a vehicle passes it.

    EQUIPMENT may be needed for the activation.
    """

    class Meta:
        name = "ActivationPoint_Dummy"
        namespace = "http://www.netex.org.uk/netex"
