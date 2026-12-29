from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .private_code import PrivateCode

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class PrivateCodesStructure:
    """
    Type for Private Codes.
    """

    private_code: Sequence[PrivateCode] = field(
        default_factory=list,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
