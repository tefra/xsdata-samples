from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_item_structure import AbstractItemStructure
from siri.models.direction_ref_structure import DirectionRefStructure
from siri.models.line_ref import LineRef
from siri.models.natural_language_string_structure import (
    NaturalLanguageStringStructure,
)
from siri.models.service_exception_enumeration import (
    ServiceExceptionEnumeration,
)
from siri.models.situation_simple_ref_structure import (
    SituationSimpleRefStructure,
)
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ServiceExceptionStructure(AbstractItemStructure):
    """
    Type for whether service is unavailable for all or some services SIRI
    2.0.

    :ivar line_ref:
    :ivar direction_ref: Reference to a LINE DIRECTION to which
        exception applies.
    :ivar stop_point_ref:
    :ivar service_status: Status of service, Service not yet started,
        Service ended for day, no service today, etc.
    :ivar notice: Text explanation of service exception.
    :ivar situation_ref: Reference to a SITUATION providing further
        information about exception
    """

    line_ref: LineRef | None = field(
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
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    service_status: ServiceExceptionEnumeration | None = field(
        default=None,
        metadata={
            "name": "ServiceStatus",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    notice: list[NaturalLanguageStringStructure] = field(
        default_factory=list,
        metadata={
            "name": "Notice",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    situation_ref: SituationSimpleRefStructure | None = field(
        default=None,
        metadata={
            "name": "SituationRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
