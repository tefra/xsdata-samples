from __future__ import annotations

from dataclasses import dataclass, field

from lido.models.date_complex_type import DateComplexType
from lido.models.text_complex_type import TextComplexType

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DateSetComplexType:
    """
    Defines display and index elements for date information.

    :ivar display_date: A display element for date information,
        corresponding to the subsequent <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#date">Date</ns0:ref> element.

        Repeated for language variants only.

        - ab: Display Date
        - ab: Free text
    :ivar date: A wrapper for the expression of a date by providing a
        set of years as earliest and latest date delimiting the
        respective span of time, usually given in the proleptic
        Gregorian calendar.

        If it is an exact date, possibly with time, repeat the same date
        (and time) in <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#earliestDate">Earliest Date</ns0:ref> and <ns0:ref
        xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="#latestDate">Latest Date</ns0:ref> elements.

        Date
    """

    class Meta:
        name = "dateSetComplexType"

    display_date: list[TextComplexType] = field(
        default_factory=list,
        metadata={
            "name": "displayDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    date: DateComplexType | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
