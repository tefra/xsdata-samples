from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_delivery_structure import (
    AbstractServiceDeliveryStructure,
)
from siri.models.dated_timetable_version_frame import (
    DatedTimetableVersionFrame,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableDeliveryStructure(AbstractServiceDeliveryStructure):
    """
    Delivery for Production Timetable Service type.

    :ivar dated_timetable_version_frame: A TIMETABLE to run on a
        specified date.
    :ivar extensions:
    :ivar version: Version number of response. fixed.
    """

    dated_timetable_version_frame: list[DatedTimetableVersionFrame] = field(
        default_factory=list,
        metadata={
            "name": "DatedTimetableVersionFrame",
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
