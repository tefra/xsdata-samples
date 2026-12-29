from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassOpenTransportModeRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    OpenTransportMode.
    """

    OPEN_TRANSPORT_MODE = "OpenTransportMode"
    SUBMODE = "Submode"
