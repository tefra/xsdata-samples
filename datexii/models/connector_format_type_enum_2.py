from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/afirEnergyInfrastructure"


class ConnectorFormatTypeEnum2(StrEnum):
    CABLE_MODE2 = "cableMode2"
    CABLE_MODE3 = "cableMode3"
    OTHER_CABLE = "otherCable"
    SOCKET = "socket"
    EXTENDED = "_extended"
