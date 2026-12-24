from __future__ import annotations

from dataclasses import dataclass, field
from decimal import Decimal

from xsdata.models.datatype import XmlDate, XmlPeriod

from aixm.models.abstract_time_primitive_type import TimePeriodPropertyType
from aixm.models.definition_type import DefinitionType
from aixm.models.string_or_ref_type import StringOrRefType

__NAMESPACE__ = "http://www.opengis.net/gml/3.2"


@dataclass(kw_only=True)
class TimeCalendarEraType(DefinitionType):
    reference_event: StringOrRefType = field(
        metadata={
            "name": "referenceEvent",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    reference_date: XmlDate | XmlPeriod = field(
        metadata={
            "name": "referenceDate",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    julian_reference: Decimal = field(
        metadata={
            "name": "julianReference",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
    epoch_of_use: TimePeriodPropertyType = field(
        metadata={
            "name": "epochOfUse",
            "type": "Element",
            "namespace": "http://www.opengis.net/gml/3.2",
        }
    )
