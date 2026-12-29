from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    AdditionalNoticeLanguage,
    BrochureDocumentReference,
    BusinessCapability,
    BusinessParty,
    BusinessPartyGroup,
    NoticeSubType,
    OperationType,
    ReceiverParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    BriefDescription,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    NoticeLanguageCode,
    NoticeTypeCode,
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    RegulatoryDomain,
    RequestedPublicationDate,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:BusinessInformation-2"
)


@dataclass(frozen=True, kw_only=True)
class BusinessInformationType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Business Information. Details
    - Definition: A document used to provide information about a business.
    - ObjectClass: Business Information

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.4
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: Publication
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Business Information
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Business Information
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - Examples: 2022-04-01
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
        - Examples: 16:20
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Version Identifier.
          Identifier
        - Definition: Identifies the current version of this Business
          Registration Information.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Previous Version
          Identifier. Identifier
        - Definition: Identifies the previous version of this Business
          Registration Information.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Previous Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1
    brief_description
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Brief_ Description.
          Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Brief
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    requested_publication_date
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Requested_ Publication
          Date. Date
        - Definition: The requested publication date for this Business
          Registration Information Notice.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTermQualifier: Requested
        - PropertyTerm: Publication Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    regulatory_domain
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Regulatory Domain. Text
        - Definition: Information about the law that defines the regulatory
          domain.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTerm: Regulatory Domain
        - RepresentationTerm: Text
        - DataType: Text. Type
    notice_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Notice Type Code. Code
        - Definition: The type of notice.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Notice Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    notice_language_code
        - ComponentType: BBIE
        - DictionaryEntryName: Business Information. Notice_ Language Code.
          Code
        - Definition: The language used for this notice.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTermQualifier: Notice
        - PropertyTerm: Language Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: ENG
    additional_notice_language
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Additional Notice_
          Language. Language
        - Definition: An additional official language used in this document.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Additional Notice
        - PropertyTerm: Language
        - AssociatedObjectClass: Language
        - RepresentationTerm: Language
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Sender_ Party. Party
        - Definition: The Party who sends this Business Registration
          Information. This Party may be the owner of this Business
          Registration Information or a third-Party who acts on behalf of
          the owner (e.g. business network).
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Receiver_ Party. Party
        - Definition: The Party who receives this Business Registration
          Information.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    business_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Business_ Party. Party
        - Definition: The Party who owns this Business Registration
          Information.
        - Cardinality: 1
        - ObjectClass: Business Information
        - PropertyTermQualifier: Business
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    brochure_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Brochure_ Document
          Reference. Document Reference
        - Definition: A reference to a company brochure document.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Brochure
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document (e.g.
          presentations).
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    business_capability
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Business_ Capability.
          Capability
        - Definition: The business capabilities of the party.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Business
        - PropertyTerm: Capability
        - AssociatedObjectClass: Capability
        - RepresentationTerm: Capability
    business_party_group
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Business_ Party Group.
          Party Group
        - Definition: A group of Business Parties.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTermQualifier: Business
        - PropertyTerm: Party Group
        - AssociatedObjectClass: Party Group
        - RepresentationTerm: Party Group
    operation_type
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Operation Type
        - Definition: The type of operation for which this document is
          created.
        - Cardinality: 0..n
        - ObjectClass: Business Information
        - PropertyTerm: Operation Type
        - AssociatedObjectClass: Operation Type
        - RepresentationTerm: Operation Type
    notice_sub_type
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Information. Notice Sub Type
        - Definition: The subtype of this notice.
        - Cardinality: 0..1
        - ObjectClass: Business Information
        - PropertyTerm: Notice Sub Type
        - AssociatedObjectClass: Notice Sub Type
        - RepresentationTerm: Notice Sub Type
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
    brief_description: tuple[BriefDescription, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BriefDescription",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    requested_publication_date: RequestedPublicationDate | None = field(
        default=None,
        metadata={
            "name": "RequestedPublicationDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    regulatory_domain: tuple[RegulatoryDomain, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RegulatoryDomain",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    notice_type_code: NoticeTypeCode | None = field(
        default=None,
        metadata={
            "name": "NoticeTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    notice_language_code: NoticeLanguageCode | None = field(
        default=None,
        metadata={
            "name": "NoticeLanguageCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    additional_notice_language: tuple[AdditionalNoticeLanguage, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "AdditionalNoticeLanguage",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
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
    sender_party: SenderParty | None = field(
        default=None,
        metadata={
            "name": "SenderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    receiver_party: ReceiverParty | None = field(
        default=None,
        metadata={
            "name": "ReceiverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    business_party: BusinessParty = field(
        metadata={
            "name": "BusinessParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    brochure_document_reference: tuple[BrochureDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BrochureDocumentReference",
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
    business_capability: tuple[BusinessCapability, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BusinessCapability",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    business_party_group: tuple[BusinessPartyGroup, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BusinessPartyGroup",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    operation_type: tuple[OperationType, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OperationType",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    notice_sub_type: NoticeSubType | None = field(
        default=None,
        metadata={
            "name": "NoticeSubType",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class BusinessInformation(BusinessInformationType):
    """
    A document used to provide information about a business.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:BusinessInformation-2"
