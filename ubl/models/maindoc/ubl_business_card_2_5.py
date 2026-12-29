from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    BrochureDocumentReference,
    BusinessCapability,
    BusinessParty,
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
    PreviousVersionId,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:BusinessCard-2"


@dataclass(frozen=True, kw_only=True)
class BusinessCardType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Business Card. Details
    - Definition: A document used to provide information about a business
      party and its business capabilities.
    - ObjectClass: Business Card

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.2
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Business Card
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Business Card
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Version Identifier. Identifier
        - Definition: Identifies the current version of this business card.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    previous_version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Previous Version Identifier.
          Identifier
        - Definition: Identifies the previous version of this business card.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTerm: Previous Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1
    brief_description
        - ComponentType: BBIE
        - DictionaryEntryName: Business Card. Brief_ Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Business Card
        - PropertyTermQualifier: Brief
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Business Card
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Sender_ Party. Party
        - Definition: The Party who sends this Business Card. This Party may
          be the owner of this Business Card or a third-Party who acts on
          behalf of the owner (e.g. business network).
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Receiver_ Party. Party
        - Definition: The Party who receives this Business Card.
        - Cardinality: 0..1
        - ObjectClass: Business Card
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    business_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Business_ Party. Party
        - Definition: The Party who owns this Business Card.
        - Cardinality: 1
        - ObjectClass: Business Card
        - PropertyTermQualifier: Business
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    brochure_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Brochure_ Document Reference.
          Document Reference
        - Definition: A reference to a company brochure document.
        - Cardinality: 0..n
        - ObjectClass: Business Card
        - PropertyTermQualifier: Brochure
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document (e.g.
          presentations).
        - Cardinality: 0..n
        - ObjectClass: Business Card
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    business_capability
        - ComponentType: ASBIE
        - DictionaryEntryName: Business Card. Business_ Capability.
          Capability
        - Definition: The business capabilities of the party.
        - Cardinality: 0..n
        - ObjectClass: Business Card
        - PropertyTermQualifier: Business
        - PropertyTerm: Capability
        - AssociatedObjectClass: Capability
        - RepresentationTerm: Capability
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


@dataclass(frozen=True, kw_only=True)
class BusinessCard(BusinessCardType):
    """
    A document used to provide information about a business party and its
    business capabilities.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:BusinessCard-2"
        )
