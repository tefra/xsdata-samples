from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://datex2.eu/schema/3/vms"


class PhysicalSupportEnum1(StrEnum):
    CENTRAL_RESERVATION_MOUNTED = "centralReservationMounted"
    GANTRY_MOUNTED = "gantryMounted"
    OVERHEAD_BRIDGE_MOUNTED = "overheadBridgeMounted"
    ROADSIDE_CANTILEVER_MOUNTED = "roadsideCantileverMounted"
    ROADSIDE_MOUNTED = "roadsideMounted"
    TRAILER_MOUNTED = "trailerMounted"
    TUNNEL_ENTRANCE_MOUNTED = "tunnelEntranceMounted"
    VEHICLE_MOUNTED = "vehicleMounted"
    EXTENDED = "_extended"
