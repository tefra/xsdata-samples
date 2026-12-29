from __future__ import annotations

from dataclasses import dataclass, field

from ooxml.models.st_proof_err import StProofErr

__NAMESPACE__ = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"


@dataclass(kw_only=True)
class CtProofErr:
    class Meta:
        name = "CT_ProofErr"

    type_value: StProofErr = field(
        metadata={
            "name": "type",
            "type": "Attribute",
            "namespace": "http://schemas.openxmlformats.org/wordprocessingml/2006/main",
        }
    )
