from __future__ import annotations

from dataclasses import dataclass, field

from .service_access_right_version_structure import (
    ServiceAccessRightVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ServiceAccessRight(ServiceAccessRightVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
