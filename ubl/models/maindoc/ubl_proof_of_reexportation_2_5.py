from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ExportingCustomsParty,
    ExportingGuarantorParty,
    GoodsItemPassportAttachment,
    GoodsItemPassportCounterfoil,
    ImportingGuarantorParty,
    ReexportationEvidence,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportation-2"
)


@dataclass(frozen=True, kw_only=True)
class ProofOfReexportationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Proof Of Reexportation. Details
    - Definition: A document providing a status or a proof that goods have
      been re-exported
    - ObjectClass: Proof Of Reexportation

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation. Version. Identifier
        - Definition: Identifies the current version of this request for
          proof
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    exporting_customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Exporting Customs_
          Party. Party
        - Definition: The Party who is competent of Customs in the exporting
          country.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Exporting Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    importing_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Importing Guarantor_
          Party. Party
        - Definition: The Party who provides the guarantee for the Goods
          while being temporarily imported. This Party is normally a chamber
          of commerce.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Importing Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    exporting_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Exporting Guarantor_
          Party. Party
        - Definition: The Party who provides the guarantee for the Goods
          while being temporarily exported. This Party is normally a chamber
          of commerce.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Exporting Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    goods_item_passport_counterfoil
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Goods Item Passport
          Counterfoil
        - Definition: One or more goods item passport or ATA Carnet
          counterfoils associated with this proof of re-exportation
        - Cardinality: 1..n
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Goods Item Passport Counterfoil
        - AssociatedObjectClass: Goods Item Passport Counterfoil
        - RepresentationTerm: Goods Item Passport Counterfoil
        - AlternativeBusinessTerms: ATA Carnet counterfoil
    reexportation_evidence
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Reexportation_
          Evidence. Evidence
        - Definition: One or more references to evidence supporting that
          goods have been re-exported
        - Cardinality: 1..n
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Reexportation
        - PropertyTerm: Evidence
        - AssociatedObjectClass: Evidence
        - RepresentationTerm: Evidence
    goods_item_passport_attachment
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Goods Item Passport_
          Attachment. Attachment
        - Definition: Attachment of the goods item passport or ATA Carnet
          related to this proof of re-exportation
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Goods Item Passport
        - PropertyTerm: Attachment
        - AssociatedObjectClass: Attachment
        - RepresentationTerm: Attachment
        - AlternativeBusinessTerms: ATA Carnet
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Additional_ Document
          Reference. Document Reference
        - Definition: One or more references to additional documents related
          to this proof of re-exportation
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    """

    ublextensions: Ublextensions | None = field(
        default=None,
        metadata={
            "name": "UBLExtensions",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonExtensionComponents-2",
        },
    )
    ublversion_id: UblversionId | None = field(
        default=None,
        metadata={
            "name": "UBLVersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    customization_id: CustomizationId | None = field(
        default=None,
        metadata={
            "name": "CustomizationID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    profile_id: ProfileId | None = field(
        default=None,
        metadata={
            "name": "ProfileID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    profile_execution_id: ProfileExecutionId | None = field(
        default=None,
        metadata={
            "name": "ProfileExecutionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    id: Id = field(
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    uuid: Uuid | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_date: IssueDate | None = field(
        default=None,
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_time: IssueTime | None = field(
        default=None,
        metadata={
            "name": "IssueTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    exporting_customs_party: ExportingCustomsParty | None = field(
        default=None,
        metadata={
            "name": "ExportingCustomsParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    importing_guarantor_party: ImportingGuarantorParty | None = field(
        default=None,
        metadata={
            "name": "ImportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    exporting_guarantor_party: ExportingGuarantorParty | None = field(
        default=None,
        metadata={
            "name": "ExportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    goods_item_passport_counterfoil: tuple[
        GoodsItemPassportCounterfoil, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "GoodsItemPassportCounterfoil",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    reexportation_evidence: tuple[ReexportationEvidence, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ReexportationEvidence",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )
    goods_item_passport_attachment: GoodsItemPassportAttachment | None = field(
        default=None,
        metadata={
            "name": "GoodsItemPassportAttachment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    additional_document_reference: tuple[AdditionalDocumentReference, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "AdditionalDocumentReference",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class ProofOfReexportation(ProofOfReexportationType):
    """
    A document providing a status or a proof that goods have been
    re-exported.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportation-2"
