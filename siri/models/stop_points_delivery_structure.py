from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.annotated_stop_point_ref import AnnotatedStopPointRef
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class StopPointsDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Response with STOP POINTs available to make requests.

    :ivar annotated_stop_point_ref:
    :ivar extensions:
    :ivar version: Version number of response. Fixed
    """

    annotated_stop_point_ref: list[AnnotatedStopPointRef] = field(
        default_factory=list,
        metadata={
            "name": "AnnotatedStopPointRef",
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
