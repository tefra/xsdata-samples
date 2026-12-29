from __future__ import annotations

from dataclasses import dataclass, field

from .communications_transport_method_enumeration import (
    CommunicationsTransportMethodEnumeration,
)
from .compression_method_enumeration import CompressionMethodEnumeration

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class TransportDescriptionStructure:
    """
    Type for implementation structure.

    Attributes:
        communications_transport_method: Communications Transport method
            used to exchange messages. Default is 'httpPost'.
        compression_method: Compression method used to compress messages
            for transmission. Default is 'none'.
    """

    communications_transport_method: CommunicationsTransportMethodEnumeration = field(
        default=CommunicationsTransportMethodEnumeration.HTTP_POST,
        metadata={
            "name": "CommunicationsTransportMethod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    compression_method: CompressionMethodEnumeration = field(
        default=CompressionMethodEnumeration.NONE,
        metadata={
            "name": "CompressionMethod",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
