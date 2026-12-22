from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDateTime

from siri.models.abstract_required_referencing_item_structure import (
    AbstractRequiredReferencingItemStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.monitoring_ref_structure import MonitoringRefStructure
from siri.models.stop_point_ref import StopPointRef

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopNoticeCancellationStructure(
    AbstractRequiredReferencingItemStructure
):
    """
    Type for Cancellation of an earlier Stop Notice.

    :ivar monitoring_ref: Reference to a stop monitoring point to which
        Notice applies.
    :ivar stop_point_ref:
    :ivar applies_from_time: In case of a delayed cancellation this time
        tells from when the cancellation applies.
    :ivar extensions:
    """

    monitoring_ref: MonitoringRefStructure = field(
        metadata={
            "name": "MonitoringRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        }
    )
    stop_point_ref: StopPointRef | None = field(
        default=None,
        metadata={
            "name": "StopPointRef",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    applies_from_time: XmlDateTime | None = field(
        default=None,
        metadata={
            "name": "AppliesFromTime",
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
