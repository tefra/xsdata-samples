from __future__ import annotations

from dataclasses import dataclass, field

__NAMESPACE__ = "http://www.lido-schema.org"


@dataclass(kw_only=True)
class DateComplexType:
    """
    Defines an expression of the date.

    :ivar earliest_date:

        - ab: An index element for the expression of an exact or
          estimated date, for instance a year or calendar date, that
          delimits the beginning of a date span.
        - ab: Earliest Date
        - ab: Controlled format

        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.iso.org/iso-8601-date-and-time-format.html">ISO
        8601: Representation of dates and times</ns0:ref>.
    :ivar latest_date:

        - ab: An index element for the expression of the exact or
          approximate date, for instance a year or calendar date, that
          delimits the end of a date span.
        - ab: Latest Date
        - ab: Controlled format

        <ns0:ref xmlns:ns0="http://www.tei-c.org/ns/1.0"
        target="https://www.iso.org/iso-8601-date-and-time-format.html">
        ISO 8601: Representation of dates and times</ns0:ref>.
    """

    class Meta:
        name = "dateComplexType"

    earliest_date: DateComplexType.EarliestDate | None = field(
        default=None,
        metadata={
            "name": "earliestDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )
    latest_date: DateComplexType.LatestDate | None = field(
        default=None,
        metadata={
            "name": "latestDate",
            "type": "Element",
            "namespace": "http://www.lido-schema.org",
        },
    )

    @dataclass(kw_only=True)
    class EarliestDate:
        """
        :ivar value:
        :ivar type_value: An attribute for the kind of earliest date,
            whether it is exact or estimated.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#earliestDate_type">Type
            of Earliest Date</ns0:ref>
        :ivar source:
        :ivar encodinganalog:
        :ivar label:
        """

        value: str = field()
        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        source: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        encodinganalog: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        label: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )

    @dataclass(kw_only=True)
    class LatestDate:
        """
        :ivar value:
        :ivar type_value: An attribute for the kind of latest date,
            whether it is, for instance, exact or estimated.

            Controlled terminology

            LIDO Terminology for <ns0:ref
            xmlns:ns0="http://www.tei-c.org/ns/1.0"
            target="../../documents/terminology-recommendation.html#latestDate_type">Type
            of Latest Date</ns0:ref>
        :ivar source:
        :ivar encodinganalog:
        :ivar label:
        """

        value: str = field()
        type_value: str | None = field(
            default=None,
            metadata={
                "name": "type",
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        source: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        encodinganalog: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
        label: str | None = field(
            default=None,
            metadata={
                "type": "Attribute",
                "namespace": "http://www.lido-schema.org",
            },
        )
