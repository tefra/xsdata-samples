from __future__ import annotations

from dataclasses import dataclass, field

from .online_service_operator_version_structure import (
    OnlineServiceOperatorVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class OnlineServiceOperator(OnlineServiceOperatorVersionStructure):
    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
