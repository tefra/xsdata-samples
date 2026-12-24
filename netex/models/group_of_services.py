from __future__ import annotations

from dataclasses import dataclass, field

from .group_of_services_version_structure import (
    GroupOfServicesVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class GroupOfServices(GroupOfServicesVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
