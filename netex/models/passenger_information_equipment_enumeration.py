from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class PassengerInformationEquipmentEnumeration(StrEnum):
    """
    Allowed values for Passenger Information Equipment.

    Attributes:
        TIMETABLE_POSTER:
        FARE_INFORMATION:
        LINE_NETWORK_PLAN:
        LINE_TIMETABLE:
        STOP_TIMETABLE:
        JOURNEY_PLANNING:
        INTERACTIVE_KIOSK:
        INFORMATION_DESK:
        NETWORK_STATUS:
        REAL_TIME_DISRUPTIONS:
        REAL_TIME_DEPARTURES:
        STATION_MAP: +v2.0
        ACOUSTIC_STATION_MAP: +v2.0
        TACTILE_STATION_MAP: +v2.0
        OTHER:
    """

    TIMETABLE_POSTER = "timetablePoster"
    FARE_INFORMATION = "fareInformation"
    LINE_NETWORK_PLAN = "lineNetworkPlan"
    LINE_TIMETABLE = "lineTimetable"
    STOP_TIMETABLE = "stopTimetable"
    JOURNEY_PLANNING = "journeyPlanning"
    INTERACTIVE_KIOSK = "interactiveKiosk"
    INFORMATION_DESK = "informationDesk"
    NETWORK_STATUS = "networkStatus"
    REAL_TIME_DISRUPTIONS = "realTimeDisruptions"
    REAL_TIME_DEPARTURES = "realTimeDepartures"
    STATION_MAP = "stationMap"
    ACOUSTIC_STATION_MAP = "acousticStationMap"
    TACTILE_STATION_MAP = "tactileStationMap"
    OTHER = "other"
