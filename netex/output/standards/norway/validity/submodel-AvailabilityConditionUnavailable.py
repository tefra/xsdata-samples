from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import DayType
from netex.models.entity_in_version_structure import DayTypesRelStructure
from netex.models.entity_in_version_structure import TimebandVersionedChildStructure
from netex.models.entity_in_version_structure import TimebandsRelStructure
from netex.models.multilingual_string import MultilingualString
from xsdata.models.datatype import XmlDateTime
from xsdata.models.datatype import XmlTime


obj = AvailabilityCondition(
    id='1',
    from_date=XmlDateTime(2016, 9, 5, 5, 0, 0, 0, 0),
    to_date=XmlDateTime(2016, 12, 8, 1, 0, 0, 0, 0),
    is_available=True,
    day_types=DayTypesRelStructure(
        day_type_ref_or_day_type_dummy=[
            DayType(
                id='1',
                version='any',
                name=MultilingualString(
                    content=[
                        'Weekdays',
                    ]
                ),
                description=MultilingualString(
                    content=[
                        'Mon, Tue, Wed, Thu, Fri',
                    ]
                ),
                timebands=TimebandsRelStructure(
                    timeband_ref_or_timeband=[
                        TimebandVersionedChildStructure(
                            start_time_or_start_event=XmlTime(5, 0, 0, 0, 0),
                            choice=[
                                XmlTime(1, 0, 0, 0, 0),
                                1,
                            ]
                        ),
                    ]
                )
            ),
            DayType(
                id='2',
                version='any',
                name=MultilingualString(
                    content=[
                        'Weekend',
                    ]
                ),
                description=MultilingualString(
                    content=[
                        'Sat, Sun',
                    ]
                ),
                timebands=TimebandsRelStructure(
                    timeband_ref_or_timeband=[
                        TimebandVersionedChildStructure(
                            start_time_or_start_event=XmlTime(7, 0, 0, 0, 0),
                            choice=[
                                XmlTime(23, 59, 59, 0, 0),
                                0,
                            ]
                        ),
                    ]
                )
            ),
        ]
    )
)
