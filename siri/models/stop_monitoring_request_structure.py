from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime, XmlDuration

from siri.models.abstract_functional_service_request_structure import (
    AbstractFunctionalServiceRequestStructure,
)
from siri.models.destination_ref_structure import DestinationRefStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.extensions_1 import Extensions1
from siri.models.include_translations import IncludeTranslations
from siri.models.line_ref_structure import LineRefStructure
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.operator_ref_structure import OperatorRefStructure
from siri.models.stop_monitoring_detail_enumeration import (
    StopMonitoringDetailEnumeration,
)
from siri.models.stop_visit_type_enumeration import StopVisitTypeEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringRequestStructure(
    AbstractFunctionalServiceRequestStructure
):
    """
    Type for Functional Service Request for Stop Monitoring Service.

    :ivar preview_interval: Forward duration for which Visits should be
        included, that is, interval before predicted arrival at the stop
        for which to include Visits: only journeys which will arrive or
        depart within this time span will be returned.
    :ivar start_time: Start time for PreviewInterval. If absent, then
        current time is assumed.
    :ivar monitoring_ref: Reference to Monitoring Point(s) about which
        data is requested. May be a STOP POINT, timing point, or a group
        of points under a single reference.
    :ivar operator_ref: Filter the results to include only Stop Visits
        for VEHICLEs run by the specified OPERATOR.
    :ivar line_ref: Filter the results to include only Stop Visits for
        VEHICLEs for the given LINE.
    :ivar direction_ref: Filter the results to include only Stop Visits
        for vehicles running in a specific relative DIRECTION, for
        example, "inbound" or "outbound". (Direction does not specify a
        destination.)
    :ivar destination_ref: Filter the results to include only journeys
        to the DESTINATION of the journey.
    :ivar stop_visit_types: Whether to include arrival Visits, departure
        Visits, or all. Default is 'all'.
    :ivar language: Preferred languages in which to return text values.
    :ivar include_translations:
    :ivar maximum_stop_visits: The maximum number of Stop Visits to
        include in a given delivery. The first n Stop Visits within the
        look ahead window are included. Only Visits within the Lookahead
        Interval are returned. The MinimumStopVisits parameter can be
        used to reduce the the number of entries for each LINE within
        the total returned.
    :ivar minimum_stop_visits_per_line: The minimum number of Stop
        Visits for a given LINE to include in a given delivery. If there
        are more Visits within the LookAheadInterval than allowed by
        MaximumStopVisits and a MinimumStopVisits value is specified,
        then at least the minimum number will be delivered for each
        LINE. I.e Stop Visits will be included even if the Stop Visits
        are later than those for some other LINE for which the minimum
        number of Stop Visits has already been supplied. This allows the
        Consumer to obtain at least one entry for every available LINE
        with vehicles approaching the stop. Only STOP Visits within the
        Look ahead Interval are returned.
    :ivar minimum_stop_visits_per_line_via: The minimum number of Stop
        Visits for a given LINE and VIA combination to include in a
        given delivery. As for MinimumStopVisitsPerLine but with Via
        also taken into account. (since SIRI 2.0)
    :ivar maximum_text_length: Maximum length of text to return for text
        elements. Default is 30.
    :ivar stop_monitoring_detail_level: Level of detail to include in
        response. Default is 'normal'.
    :ivar include_situations: Whether any related SITUATIONs should be
        included in the ServiceDelivery. Default is 'false'. (since SIRI
        2.0)
    :ivar maximum_number_of_calls: If calls are to be returned, maximum
        number of calls to include in response. If absent, exclude all
        calls.
    :ivar extensions:
    :ivar version: Version number of request.
    """

    preview_interval: XmlDuration | None = field(
        default=None,
        metadata={
            "name": "PreviewInterval",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "min_inclusive": XmlDuration("PT0S"),
        },
    )
    start_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "StartTime",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    operator_ref: OperatorRefStructure | None = field(
        default=None,
        metadata={
            "name": "OperatorRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    line_ref: LineRefStructure | None = field(
        default=None,
        metadata={
            "name": "LineRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    direction_ref: DirectionRefStructure | None = field(
        default=None,
        metadata={
            "name": "DirectionRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    destination_ref: DestinationRefStructure | None = field(
        default=None,
        metadata={
            "name": "DestinationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_visit_types: StopVisitTypeEnumeration | None = field(
        default=None,
        metadata={
            "name": "StopVisitTypes",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "all",
        },
    )
    language: list[str] = field(
        default_factory=list,
        metadata={
            "name": "Language",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "en",
        },
    )
    include_translations: IncludeTranslations | None = field(
        default=None,
        metadata={
            "name": "IncludeTranslations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_stop_visits: int | None = field(
        default=None,
        metadata={
            "name": "MaximumStopVisits",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    minimum_stop_visits_per_line: int | None = field(
        default=None,
        metadata={
            "name": "MinimumStopVisitsPerLine",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    minimum_stop_visits_per_line_via: int | None = field(
        default=None,
        metadata={
            "name": "MinimumStopVisitsPerLineVia",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    maximum_text_length: int | None = field(
        default=None,
        metadata={
            "name": "MaximumTextLength",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "30",
        },
    )
    stop_monitoring_detail_level: StopMonitoringDetailEnumeration | None = (
        field(
            default=None,
            metadata={
                "name": "StopMonitoringDetailLevel",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
                "empty_value": "normal",
            },
        )
    )
    include_situations: bool | None = field(
        default=None,
        metadata={
            "name": "IncludeSituations",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
            "empty_value": "false",
        },
    )
    maximum_number_of_calls: (
        StopMonitoringRequestStructure.MaximumNumberOfCalls | None
    ) = field(
        default=None,
        metadata={
            "name": "MaximumNumberOfCalls",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    extensions: Extensions1 | None = field(
        default=None,
        metadata={
            "name": "Extensions",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    version: str = field(
        default="2.3",
        metadata={
            "type": "Attribute",
        },
    )

    @dataclass(kw_only=True)
    class MaximumNumberOfCalls:
        """
        :ivar previous: Maximum number of ONWARDS CALLs to include in
            results. Only applies if StopMonitoringDetailLevel of
            'calls' specified. Zero for none. If
            StopMonitoringDetailLevel of 'calls' specified but
            MaximumNumberOfCalls.Previous absent, include all ONWARDS
            CALLs.
        :ivar onwards: Maximum number of ONWARDS CALLs to include in
            results. Zero for none. Only applies if
            StopMonitoringDetailLevel of 'calls'specified. Zero for
            none. If StopMonitoringDetailLevel of 'calls' specified but
            MaximumNumberOfCalls.Onwards absent, include all ONWARDS
            CALLs.
        """

        previous: int | None = field(
            default=None,
            metadata={
                "name": "Previous",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
        onwards: int | None = field(
            default=None,
            metadata={
                "name": "Onwards",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
