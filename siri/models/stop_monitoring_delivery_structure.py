from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitored_stop_visit import MonitoredStopVisit
from siri.models.monitored_stop_visit_cancellation import (
    MonitoredStopVisitCancellation,
)
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.service_exception import ServiceException
from siri.models.stop_line_notice import StopLineNotice
from siri.models.stop_line_notice_cancellation import (
    StopLineNoticeCancellation,
)
from siri.models.stop_notice import StopNotice
from siri.models.stop_notice_cancellation import StopNoticeCancellation

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopMonitoringDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Type for Delivery for Stop Monitoring Service.

    :ivar monitoring_ref: Reference to a stop monitoring point (LOGICAL
        DISPLAY that was requested. This can be used to return the
        reference to the requested Monitoring Point if there are no stop
        visits for the stop. Normally there will only be one. SIRI v1.3
    :ivar monitoring_name: Name to use to describe monitoring point
        (Stop or display). Normally Consumer will already have access to
        this in its reference data but may be included to increase
        utility of delivery data i to devices that do not hold reference
        data, e.g. for SIRI LITE services (since SIRI 2.0).
    :ivar monitored_stop_visit:
    :ivar monitored_stop_visit_cancellation:
    :ivar stop_line_notice:
    :ivar stop_line_notice_cancellation:
    :ivar stop_notice: Notice for stop. (SIRI 2.0++)
    :ivar stop_notice_cancellation: Reference to an previously
        communicated Notice which should now be removed from the
        arrival/departure board for the stop. (SIRI 2.0++)
    :ivar service_exception: Information about unavailablilty of some or
        all services at the SIRI 2.0
    :ivar note: Text associated with whole delivery. (Unbounded since
        SIRI 2.0)
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    monitoring_ref: list[MonitoringRefStructure] = field(
        default_factory=list,
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitoring_name: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "MonitoringName",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored_stop_visit: list[MonitoredStopVisit] = field(
        default_factory=list,
        metadata={
            "name": "MonitoredStopVisit",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    monitored_stop_visit_cancellation: list[MonitoredStopVisitCancellation] = (
        field(
            default_factory=list,
            metadata={
                "name": "MonitoredStopVisitCancellation",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
    )
    stop_line_notice: list[StopLineNotice] = field(
        default_factory=list,
        metadata={
            "name": "StopLineNotice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_line_notice_cancellation: list[StopLineNoticeCancellation] = field(
        default_factory=list,
        metadata={
            "name": "StopLineNoticeCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_notice: list[StopNotice] = field(
        default_factory=list,
        metadata={
            "name": "StopNotice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    stop_notice_cancellation: list[StopNoticeCancellation] = field(
        default_factory=list,
        metadata={
            "name": "StopNoticeCancellation",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_exception: list[ServiceException] = field(
        default_factory=list,
        metadata={
            "name": "ServiceException",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    note: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Note",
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
