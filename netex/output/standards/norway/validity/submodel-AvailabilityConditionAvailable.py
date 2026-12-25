from netex.models.entity_in_version_structure import AvailabilityCondition
from netex.models.entity_in_version_structure import OperatingDay
from netex.models.entity_in_version_structure import OperatingDaysRelStructure
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlDuration
from xsdata.models.datatype import XmlTime


obj = AvailabilityCondition(
    id='1',
    is_available=False,
    operating_days=OperatingDaysRelStructure(
        operating_day_ref_or_operating_day=[
            OperatingDay(
                id='1',
                calendar_date=XmlDate(2016, 9, 5),
                earliest_time=XmlTime(5, 0, 0, 0),
                day_length=XmlDuration("PT20H")
            ),
            OperatingDay(
                id='2',
                calendar_date=XmlDate(2016, 9, 6),
                earliest_time=XmlTime(5, 0, 0, 0),
                day_length=XmlDuration("PT20H")
            ),
            OperatingDay(
                id='3',
                calendar_date=XmlDate(2016, 9, 7),
                earliest_time=XmlTime(5, 0, 0, 0),
                day_length=XmlDuration("PT20H")
            ),
        ]
    )
)
