from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .local_service_version_structure import LocalServiceVersionStructure
from .money_service_enumeration import MoneyServiceEnumeration

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class MoneyServiceVersionStructure(LocalServiceVersionStructure):
    """
    Type for MONEY SERVICE.

    Attributes:
        service_list: MONEY SERVICEs available.
    """

    class Meta:
        name = "MoneyService_VersionStructure"

    service_list: Sequence[MoneyServiceEnumeration] = field(
        default_factory=list,
        metadata={
            "name": "ServiceList",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "tokens": True,
            "required": True,
        },
    )
