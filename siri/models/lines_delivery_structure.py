from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.annotated_line_ref import AnnotatedLineRef
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class LinesDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Response with LINEs available to make requests.

    :ivar annotated_line_ref:
    :ivar extensions:
    :ivar version: Version number of response. Fixed.
    """

    annotated_line_ref: list[AnnotatedLineRef] = field(
        default_factory=list,
        metadata={
            "name": "AnnotatedLineRef",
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
