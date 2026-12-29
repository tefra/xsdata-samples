from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .local_service_version_structure import LocalServiceVersionStructure
from .retail_service_enumeration import RetailServiceEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class RetailServiceVersionStructure(LocalServiceVersionStructure):
    """
    Type for RETAIL SERVICE.

    Attributes:
        service_list: RETAIL SERVICEs available.
    """

    class Meta:
        name = "RetailService_VersionStructure"

    service_list: Sequence[RetailServiceEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ServiceList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
            "required": True,
        },
    )
