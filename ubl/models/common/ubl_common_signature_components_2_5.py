from __future__ import annotations

from dataclasses import dataclass, field

from .ubl_signature_aggregate_components_2_5 import SignatureInformation

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:CommonSignatureComponents-2"
)


@dataclass(frozen=True, kw_only=True)
class UbldocumentSignaturesType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: UBL Document Signatures. Details
    - Definition: This class collects all signature information for a
      document.
    - ObjectClass: UBL Document Signatures

    Parameters
    ----------
    signature_information
        - ComponentType: ASBIE
        - DictionaryEntryName: UBL Document Signatures. Signature
          Information
        - Definition: Each of these is scaffolding for a single digital
          signature.
        - Cardinality: 1..n
        - ObjectClass: UBL Document Signatures
        - PropertyTerm: Signature Information
        - AssociatedObjectClass: Signature Information
        - RepresentationTerm: Signature Information
    """

    class Meta:
        name = "UBLDocumentSignaturesType"

    signature_information: tuple[SignatureInformation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "SignatureInformation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:SignatureAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class UbldocumentSignatures(UbldocumentSignaturesType):
    """
    This class collects all signature information for a document.
    """

    class Meta:
        name = "UBLDocumentSignatures"
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:CommonSignatureComponents-2"
