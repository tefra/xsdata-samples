from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any

from .capping_rule_versioned_child_structure import (
    CappingRuleVersionedChildStructure,
)

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class CappingRule(CappingRuleVersionedChildStructure):
    """
    Rule about capping for a mode.

    Attributes:
        private_codes: A list of private codes that uniquely identify
            the element. May be used for inter-operating with other
            (legacy) systems. +v2.0
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    private_codes: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
