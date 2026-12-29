from __future__ import annotations

from dataclasses import dataclass, field

from .type_of_proof_value_structure import TypeOfProofValueStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class TypeOfProof(TypeOfProofValueStructure):
    """
    TYPE of PROOF of identity required. +v1.2.2.

    Attributes:
        id: Identifier of TYPE OF PROOF .
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
