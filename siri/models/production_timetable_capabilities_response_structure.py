from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_service_capabilities_response_structure import (
    AbstractServiceCapabilitiesResponseStructure,
)
from siri.models.extensions_1 import Extensions1
from siri.models.production_timetable_permissions import (
    ProductionTimetablePermissions,
)
from siri.models.production_timetable_service_capabilities import (
    ProductionTimetableServiceCapabilities,
)

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ProductionTimetableCapabilitiesResponseStructure(
    AbstractServiceCapabilitiesResponseStructure
):
    """
    Type for Delivery for ProductionTimetable Capability.

    :ivar production_timetable_service_capabilities:
    :ivar production_timetable_permissions:
    :ivar extensions:
    :ivar version: Version number of response. fixed.
    """

    production_timetable_service_capabilities: (
        ProductionTimetableServiceCapabilities | None
    ) = field(
        default=None,
        metadata={
            "name": "ProductionTimetableServiceCapabilities",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    production_timetable_permissions: ProductionTimetablePermissions | None = (
        field(
            default=None,
            metadata={
                "name": "ProductionTimetablePermissions",
                "type": "Element",
                "namespace": "http://www.siri.org.uk/siri",
            },
        )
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
