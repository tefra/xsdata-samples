from __future__ import annotations

from dataclasses import dataclass, field

from .distribution_channel_version_structure import (
    DistributionChannelVersionStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class DistributionChannel(DistributionChannelVersionStructure):
    """
    A type of outlet for selling a product.

    Attributes:
        id: Identifier of ENTITY.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
