from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ExternalLinkType(RegistryObjectType):
    """
    ExternalLink is the mapping of the same named interface in ebRIM.

    It extends RegistryObject.
    """

    external_uri: str = field(
        metadata={
            "name": "externalURI",
            "type": "Attribute",
        }
    )
