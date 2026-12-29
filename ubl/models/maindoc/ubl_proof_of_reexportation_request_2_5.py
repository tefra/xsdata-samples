from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ExportingGuarantorParty,
    ImportingCustomsParty,
    ImportingGuarantorParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    GoodsItemPassportCounterfoilId,
    GoodsItemPassportId,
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

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportationRequest-2"


@dataclass(frozen=True, kw_only=True)
class ProofOfReexportationRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Proof Of Reexportation Request. Details
    - Definition: A document requesting the status or proof that goods have
      been re-exported
    - ObjectClass: Proof Of Reexportation Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.3
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Version.
          Identifier
        - Definition: Identifies the current version of this request for
          proof
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    goods_item_passport_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Goods Item
          Passport. Identifier
        - Definition: The identifier of the goods item passport or ATA
          Carnet of the goods
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Goods Item Passport
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: ATA Carnet number
    goods_item_passport_counterfoil_id
        - ComponentType: BBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Goods Item
          Passport Counterfoil. Identifier
        - Definition: A reference to a counterfoil of the goods item
          passport or ATA Carnet
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTerm: Goods Item Passport Counterfoil
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: ATA Carnet counterfoil number
    importing_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Importing
          Guarantor_ Party. Party
        - Definition: The Party who on behalf of their Customs Authority
          issues the Proof of Reexportation. This Party is normally a
          chamber of commerce.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTermQualifier: Importing Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    exporting_guarantor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Exporting
          Guarantor_ Party. Party
        - Definition: The Party who is fiscally responsible for the Goods
          Item Passport counterfoils which the Customs Party is requesting.
          This Party is normally a chamber of commerce.
        - Cardinality: 1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTermQualifier: Exporting Guarantor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    importing_customs_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Importing
          Customs_ Party. Party
        - Definition: The Party who originally requests the Proof of
          Reexportation.
        - Cardinality: 0..1
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTermQualifier: Importing Customs
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Additional_
          Document Reference. Document Reference
        - Definition: One or more references to additional documents related
          to this request
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Request
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Proof Of Reexportation Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Proof Of Reexportation Request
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
    goods_item_passport_id: GoodsItemPassportId = field(
        metadata={
            "name": "GoodsItemPassportID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    goods_item_passport_counterfoil_id: (
        GoodsItemPassportCounterfoilId | None
    ) = field(
        default=None,
        metadata={
            "name": "GoodsItemPassportCounterfoilID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    importing_guarantor_party: ImportingGuarantorParty = field(
        metadata={
            "name": "ImportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    exporting_guarantor_party: ExportingGuarantorParty = field(
        metadata={
            "name": "ExportingGuarantorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    importing_customs_party: ImportingCustomsParty | None = field(
        default=None,
        metadata={
            "name": "ImportingCustomsParty",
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
class ProofOfReexportationRequest(ProofOfReexportationRequestType):
    """
    A document requesting the status or proof that goods have been
    re-exported.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ProofOfReexportationRequest-2"
