from __future__ import annotations

from dataclasses import dataclass, field

from .contract_version_structure import ContractVersionStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class Contract(ContractVersionStructure):
    """
    A CONTRACT between ORGANISATIONs to supply services or goods.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
