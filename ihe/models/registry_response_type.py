from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_error_list import RegistryErrorList
from ihe.models.slot_list_type import SlotListType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryResponseType:
    """
    Base type for all ebXML Registry responses.
    """

    response_slot_list: SlotListType | None = field(
        default=None,
        metadata={
            "name": "ResponseSlotList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
        },
    )
    registry_error_list: RegistryErrorList | None = field(
        default=None,
        metadata={
            "name": "RegistryErrorList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
        },
    )
    status: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    request_id: str | None = field(
        default=None,
        metadata={
            "name": "requestId",
            "type": "Attribute",
        },
    )
