from __future__ import annotations

from dataclasses import dataclass, field

from datexii.models.activation_status import ActivationStatus
from datexii.models.extension_type import ExtensionType
from datexii.models.header_information import HeaderInformation
from datexii.models.payload_publication import PayloadPublication
from datexii.models.predefined_condition_publication_versioned_reference_2 import (
    PredefinedConditionPublicationVersionedReference2,
)

__NAMESPACE__ = "http://datex2.eu/schema/3/controlledZone"


@dataclass(kw_only=True)
class DynamicActivationStatusPublication(PayloadPublication):
    predefined_condition_publication_reference: list[
        PredefinedConditionPublicationVersionedReference2
    ] = field(
        default_factory=list,
        metadata={
            "name": "predefinedConditionPublicationReference",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    header_information: HeaderInformation = field(
        metadata={
            "name": "headerInformation",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        }
    )
    activation_status: list[ActivationStatus] = field(
        default_factory=list,
        metadata={
            "name": "activationStatus",
            "type": "Element",
            "namespace": "http://datex2.eu/schema/3/controlledZone",
        },
    )
    dynamic_activation_status_publication_extension: ExtensionType | None = (
        field(
            default=None,
            metadata={
                "name": "_dynamicActivationStatusPublicationExtension",
                "type": "Element",
                "namespace": "http://datex2.eu/schema/3/controlledZone",
            },
        )
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
