from __future__ import annotations

from dataclasses import dataclass, field

from xsdata.models.datatype import XmlDuration

from ihe.models.registry_object_type import RegistryObjectType

__NAMESPACE__ = "urn:oasis:names:tc:ebxml-regrep:xsd:rim:3.0"


@dataclass(kw_only=True)
class FederationType(RegistryObjectType):
    """
    Mapping of the same named interface in ebRIM.
    """

    replication_sync_latency: XmlDuration = field(
        default=XmlDuration("P1D"),
        metadata={
            "name": "replicationSyncLatency",
            "type": "Attribute",
        },
    )
