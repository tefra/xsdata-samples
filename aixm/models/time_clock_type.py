from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlTime

from aixm.models.string_or_ref_type import StringOrRefType
from aixm.models.time_calendar_property_type import TimeCalendarPropertyType
from aixm.models.time_reference_system_type import TimeReferenceSystemType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeClockType(TimeReferenceSystemType):
    reference_event: StringOrRefType = field(
        metadata={
            "name": "referenceEvent",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    reference_time: XmlTime = field(
        metadata={
            "name": "referenceTime",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    utc_reference: XmlTime = field(
        metadata={
            "name": "utcReference",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    date_basis: list[TimeCalendarPropertyType] = field(
        default_factory=list,
        metadata={
            "name": "dateBasis",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        },
    )
