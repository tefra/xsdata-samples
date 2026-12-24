from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.slot_list_type import SlotListType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0"


@dataclass(kw_only=True)
class RegistryRequestType:
    """
    Base type for all ebXML Registry requests.
    """

    request_slot_list: SlotListType | None = field(
        default=None,
        metadata={
            "name": "RequestSlotList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rs:3.0",
        },
    )
    id: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
    comment: str | None = field(
        default=None,
        metadata={
            "type": "Attribute",
        },
    )
