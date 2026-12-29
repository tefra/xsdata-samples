from __future__ import annotations

from dataclasses import dataclass, field

from .control_centre_version_structure import ControlCentreVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ControlCentre(ControlCentreVersionStructure):
    """
    An ORGANISATION PART for an operational team who are responsible for
    issuing commands to control the services.

    Attributes:
        id: Identifier of CONTROL CENTRE.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
