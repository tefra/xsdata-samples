from __future__ import annotations

from dataclasses import dataclass, field

from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.version_info_type import VersionInfoType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class ExtrinsicObjectType(RegistryObjectType):
    """
    ExtrinsicObject is the mapping of the same named interface in ebRIM.

    It extends RegistryObject.
    """

    content_version_info: VersionInfoType | None = field(
        default=None,
        metadata={
            "name": "ContentVersionInfo",
            "type": "Element",
            "namespace": "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0",
        },
    )
    mime_type: str = field(
        default="application/octet-stream",
        metadata={
            "name": "mimeType",
            "type": "Attribute",
            "max_length": 256,
        },
    )
    is_opaque: bool = field(
        default=False,
        metadata={
            "name": "isOpaque",
            "type": "Attribute",
        },
    )
