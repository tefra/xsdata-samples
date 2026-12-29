from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field

from .authority_ref import AuthorityRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .operator_ref import OperatorRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TransportOrganisationRefsRelStructure(OneToManyRelationshipStructure):
    """
    Type for a list of references to an OPERATOR.
    """

    class Meta:
        name = "transportOrganisationRefs_RelStructure"

    transport_organisation_ref: Sequence[AuthorityRef | OperatorRef] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "AuthorityRef",
                    "type": AuthorityRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OperatorRef",
                    "type": OperatorRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )
