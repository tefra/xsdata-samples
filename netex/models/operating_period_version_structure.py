from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from .entity_in_version_structure import DataManagedObjectStructure
from .holiday_type_enumeration import HolidayTypeEnumeration
from .multilingual_string import MultilingualString
from .operating_day_ref_structure import OperatingDayRefStructure
from .season_enumeration import SeasonEnumeration
from .service_calendar_ref import ServiceCalendarRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OperatingPeriodVersionStructure(DataManagedObjectStructure):
    """
    Type for an OPERATING PERIOD.

    Attributes:
        service_calendar_ref: Reference to parent Calendar. If given by
            context, does not need to be given.
        name: Name of OPERATING PERIOD.
        short_name: Short Name of OPERATING PERIOD.
        from_operating_day_ref_or_from_date:
        to_operating_day_ref_or_to_date:
        holiday_type: Whether days of OPERATING PERIOD are all in a
            holiday.
        season: Season in which OPERATING PERIOD falls.
    """

    class Meta:
        name = "OperatingPeriod_VersionStructure"

    service_calendar_ref: ServiceCalendarRef | None = field(
        default=None,
        metadata={
            "name": "ServiceCalendarRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "Name",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    short_name: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "ShortName",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    from_operating_day_ref_or_from_date: (
        OperatingDayRefStructure | XmlDateTime
    ) = field(
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "FromOperatingDayRef",
                    "type": OperatingDayRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FromDate",
                    "type": XmlDateTime,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        }
    )
    to_operating_day_ref_or_to_date: (
        OperatingDayRefStructure | XmlDateTime | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "ToOperatingDayRef",
                    "type": OperatingDayRefStructure,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "ToDate",
                    "type": XmlDateTime,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    holiday_type: Sequence[HolidayTypeEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "HolidayType",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "AnyDay",
        },
    )
    season: Sequence[SeasonEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "Season",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "empty_value": "Perennially",
            "max_occurs": 5,
        },
    )
