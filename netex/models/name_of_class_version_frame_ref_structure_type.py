from __future__ import annotations

from enum import StrEnum

__NAMESPACE__ = "http://www.netex.org.uk/netex"


class NameOfClassVersionFrameRefStructureType(StrEnum):
    """
    Type for all concrete EntityStructures that can be referenced from
    VersionFrame.
    """

    COMPOSITE_FRAME = "CompositeFrame"
    DRIVER_SCHEDULE_FRAME = "DriverScheduleFrame"
    FARE_FRAME = "FareFrame"
    FARE_PRICE_FRAME = "FarePriceFrame"
    GENERAL_FRAME = "GeneralFrame"
    INFRASTRUCTURE_FRAME = "InfrastructureFrame"
    MOBILITY_JOURNEY_FRAME = "MobilityJourneyFrame"
    MOBILITY_SERVICE_FRAME = "MobilityServiceFrame"
    RESOURCE_FRAME = "ResourceFrame"
    SALES_TRANSACTION_FRAME = "SalesTransactionFrame"
    SERVICE_CALENDAR_FRAME = "ServiceCalendarFrame"
    SERVICE_FRAME = "ServiceFrame"
    SITE_FRAME = "SiteFrame"
    TIMETABLE_FRAME = "TimetableFrame"
    VEHICLE_SCHEDULE_FRAME = "VehicleScheduleFrame"
