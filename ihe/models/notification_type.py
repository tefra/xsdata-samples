from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_list_type import RegistryObjectList
from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class NotificationType(RegistryObjectType):
    """
    Notification of registry events.
    """

    registry_object_list: RegistryObjectList = field(
        metadata={
            "name": "RegistryObjectList",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        }
    )
    subscription: str = field(
        metadata={
            "type": "Attribute",
        }
    )
