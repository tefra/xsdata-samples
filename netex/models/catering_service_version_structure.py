from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .catering_service_enumeration import CateringServiceEnumeration
from .local_service_version_structure import LocalServiceVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CateringServiceVersionStructure(LocalServiceVersionStructure):
    """
    Type for CATERING SERVICE.

    Attributes:
        service_list: CATERING SERVICEs available.
    """

    class Meta:
        name = "CateringService_VersionStructure"

    service_list: Sequence[CateringServiceEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ServiceList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
            "required": True,
        },
    )
