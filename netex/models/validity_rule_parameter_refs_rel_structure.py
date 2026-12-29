from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .validity_rule_parameter_ref import ValidityRuleParameterRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class ValidityRuleParameterRefsRelStructure(OneToManyRelationshipStructure):
    """
    A collection of one or more VALIDITY RULE PARAMETERs.
    """

    class Meta:
        name = "validityRuleParameterRefs_RelStructure"

    validity_rule_parameter_ref: Sequence[ValidityRuleParameterRef] = field(
        default_factory=list,
        metadata={
            "name": "ValidityRuleParameterRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_occurs": 1,
        },
    )
