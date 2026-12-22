from __future__ import annotations

from dataclasses import dataclass, field

from siri.models.abstract_discovery_delivery_structure import (
    AbstractDiscoveryDeliveryStructure,
)
from siri.models.annotated_connection_link_ref import (
    AnnotatedConnectionLinkRef,
)
from siri.models.extensions_1 import Extensions1

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class ConnectionLinksDeliveryStructure(AbstractDiscoveryDeliveryStructure):
    """
    Response with CONNECTION LINKs available to make requests. +SIR v2.0.

    :ivar annotated_connection_link_ref:
    :ivar extensions:
    :ivar version: Version number of response. Fixed.
    """

    annotated_connection_link_ref: list[AnnotatedConnectionLinkRef] = field(
        default_factory=list,
        metadata={
            "name": "AnnotatedConnectionLinkRef",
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
        init=False,
        default="2.1",
        metadata={
            "type": "Attribute",
            "required": True,
        },
    )
