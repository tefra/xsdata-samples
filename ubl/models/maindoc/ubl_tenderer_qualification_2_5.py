from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    ContractingParty,
    Evidence,
    Signature,
    TendererPartyQualification,
)
from ..common.ubl_common_basic_components_2_5 import (
    ContractFolderId,
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:TendererQualification-2"
)


@dataclass(frozen=True, kw_only=True)
class TendererQualificationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Tenderer Qualification. Details
    - Definition: A document declaring the qualifications of a tenderer.
    - ObjectClass: Tenderer Qualification

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Tenderer Qualification
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    contract_folder_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Contract Folder
          Identifier. Identifier
        - Definition: An identifier, assigned by the sender, for the process
          file (i.e., record) to which this document belongs.
        - Cardinality: 1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Contract Folder Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Version. Identifier
        - Definition: Indicates the current version of the Tenderer
          Qualification.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Tenderer Qualification. Previous_ Version.
          Identifier
        - Definition: Identifies the previous version of the Tenderer
          Qualification which is superceded by this version.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTermQualifier: Previous
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.0
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Tenderer Qualification. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    tenderer_party_qualification
        - ComponentType: ASBIE
        - DictionaryEntryName: Tenderer Qualification. Tenderer Party
          Qualification
        - Definition: A specific qualification of the Tenderer.
        - Cardinality: 1..n
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Tenderer Party Qualification
        - AssociatedObjectClass: Tenderer Party Qualification
        - RepresentationTerm: Tenderer Party Qualification
    contracting_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Tenderer Qualification. Contracting Party
        - Definition: The contracting party.
        - Cardinality: 0..1
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Contracting Party
        - AssociatedObjectClass: Contracting Party
        - RepresentationTerm: Contracting Party
    evidence
        - ComponentType: ASBIE
        - DictionaryEntryName: Tenderer Qualification. Evidence
        - Definition: An evidentiary document supporting Tenderer
          qualifications.
        - Cardinality: 0..n
        - ObjectClass: Tenderer Qualification
        - PropertyTerm: Evidence
        - AssociatedObjectClass: Evidence
        - RepresentationTerm: Evidence
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Tenderer Qualification. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Tenderer Qualification
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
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
    copy_indicator: CopyIndicator | None = field(
        default=None,
        metadata={
            "name": "CopyIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    uuid: Uuid | None = field(
        default=None,
        metadata={
            "name": "UUID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    contract_folder_id: ContractFolderId = field(
        metadata={
            "name": "ContractFolderID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    issue_date: IssueDate = field(
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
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
    previous_version_id: PreviousVersionId | None = field(
        default=None,
        metadata={
            "name": "PreviousVersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    signature: tuple[Signature, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Signature",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    tenderer_party_qualification: tuple[TendererPartyQualification, ...] = (
        field(
            default_factory=tuple,
            metadata={
                "name": "TendererPartyQualification",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
                "min_occurs": 1,
            },
        )
    )
    contracting_party: ContractingParty | None = field(
        default=None,
        metadata={
            "name": "ContractingParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    evidence: tuple[Evidence, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Evidence",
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


@dataclass(frozen=True, kw_only=True)
class TendererQualification(TendererQualificationType):
    """
    A document declaring the qualifications of a tenderer.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TendererQualification-2"
