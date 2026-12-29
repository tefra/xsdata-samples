from __future__ import annotations

from dataclasses import dataclass, field

from .ubl_common_basic_components_2_5 import Id
from .ubl_signature_basic_components_2_5 import ReferencedSignatureId
from .ubl_xmldsig_core_schema_2_5 import Signature

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:SignatureAggregateComponents-2"


@dataclass(frozen=True, kw_only=True)
class SignatureInformationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Signature Information. Details
    - Definition: This class captures a single signature and optionally
      associates to a signature in the document with the corresponding
      identifier.
    - ObjectClass: Signature Information

    Parameters
    ----------
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Signature Information. Identifier
        - Definition: This specifies the identifier of the signature
          distinguishing it from other signatures.
        - Cardinality: 0..1
        - ObjectClass: Signature Information
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    referenced_signature_id
        - ComponentType: BBIE
        - DictionaryEntryName: Signature Information. Referenced Signature
          Identifier. Identifier
        - Definition: This associates this signature with the identifier of
          a signature business object in the document.
        - Cardinality: 0..1
        - ObjectClass: Signature Information
        - PropertyTerm: Referenced Signature Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    signature
        This is a single digital signature as defined by the W3C
        specification.
    """

    id: Id | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    referenced_signature_id: ReferencedSignatureId | None = field(
        default=None,
        metadata={
            "name": "ReferencedSignatureID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:SignatureBasicComponents-2",
        },
    )
    signature: Signature | None = field(
        default=None,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "http://www.w3.org/2000/09/xmldsig#",
        },
    )


@dataclass(frozen=True, kw_only=True)
class SignatureInformation(SignatureInformationType):
    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:SignatureAggregateComponents-2"
