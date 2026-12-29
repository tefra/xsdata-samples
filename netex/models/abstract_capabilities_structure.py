from __future__ import annotations

from dataclasses import dataclass, field

from .capability_general_interaction_structure import (
    CapabilityGeneralInteractionStructure,
)
from .transport_description_structure import TransportDescriptionStructure

__NAMESPACE__ = "http://www.siri.org.uk/siri"


@dataclass(kw_only=True)
class AbstractCapabilitiesStructure:
    """
    Type for Capabilities of StopMonitopring Service.

    Attributes:
        general_interaction: General capabilities common to all SIRI
            service request types.
        transport_description: Implementation properties common to all
            request types.
    """

    general_interaction: CapabilityGeneralInteractionStructure | None = field(
        default=None,
        metadata={
            "name": "GeneralInteraction",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
    transport_description: TransportDescriptionStructure | None = field(
        default=None,
        metadata={
            "name": "TransportDescription",
            "type": "Element",
            "namespace": "http://www.siri.org.uk/siri",
        },
    )
