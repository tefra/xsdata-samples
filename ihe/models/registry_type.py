from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from ihe.models.registry_object_type import RegistryObjectType
from ihe.models.registry_type_conformance_profile import (
    RegistryTypeConformanceProfile,
)

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class RegistryType(RegistryObjectType):
    """
    Mapping of the same named interface in ebRIM.
    """

    operator: str = field(
        metadata={
            "type": "Attribute",
        }
    )
    specification_version: str = field(
        metadata={
            "name": "specificationVersion",
            "type": "Attribute",
        }
    )
    replication_sync_latency: XmlDuration = field(
        default=XmlDuration("P1D"),
        metadata={
            "name": "replicationSyncLatency",
            "type": "Attribute",
        },
    )
    cataloging_latency: XmlDuration = field(
        default=XmlDuration("P1D"),
        metadata={
            "name": "catalogingLatency",
            "type": "Attribute",
        },
    )
    conformance_profile: RegistryTypeConformanceProfile = field(
        default=RegistryTypeConformanceProfile.REGISTRY_LITE,
        metadata={
            "name": "conformanceProfile",
            "type": "Attribute",
        },
    )
