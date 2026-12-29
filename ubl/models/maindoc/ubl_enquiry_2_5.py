from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    Attachment,
    RequestorParty,
    ResponderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    LatestReplyDate,
    LatestReplyTime,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Enquiry-2"


@dataclass(frozen=True, kw_only=True)
class EnquiryType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Enquiry. Details
    - Definition: A document sent by a requestor to a responder resquesting
      information about a particular business process.
    - EndorsedCardinality: 0
    - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use Document
      Status Request instead.
    - ObjectClass: Enquiry

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Identifier
        - Definition: An identifier for this document, assigned by the
          requestor.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Issue Date. Date
        - Definition: The date, assigned by the requestor, at which this
          enquiry was issued.
        - Cardinality: 1
        - ObjectClass: Enquiry
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Issue Time. Time
        - Definition: The time, assigned by the requestor, at which this
          enquiry was issued.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    latest_reply_date
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Latest_ Reply Date. Date
        - Definition: The date, assigned by the requestor, by which this
          enquiry will be replied.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Latest
        - PropertyTerm: Reply Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    latest_reply_time
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Latest_ Reply Time. Time
        - Definition: The time, assigned by the requestor, by which this
          enquiry will be replied.
        - Cardinality: 0..1
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Latest
        - PropertyTerm: Reply Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Enquiry. Description. Text
        - Definition: Free-form text-only description pertinent to this
          document, conveying information that is not contained explicitly
          in other structures.
        - Cardinality: 0..n
        - ObjectClass: Enquiry
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Enquiry. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Enquiry
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    requestor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Enquiry. Requestor_ Party. Party
        - Definition: The Party who issues this Enquiry.
        - Cardinality: 1
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Requestor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    responder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Enquiry. Responder_ Party. Party
        - Definition: The Party who responds to this Enquiry.
        - Cardinality: 1
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Responder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Enquiry. Additional_ Document Reference.
          Document Reference
        - Definition: References to relevant documents for the enquiry such
          as the Contract folder or the lot in the eTendering.
        - Cardinality: 0..n
        - ObjectClass: Enquiry
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    attachment
        - ComponentType: ASBIE
        - DictionaryEntryName: Enquiry. Attachment
        - Definition: Attachment that includes file-based enquiry.
        - Cardinality: 0..n
        - ObjectClass: Enquiry
        - PropertyTerm: Attachment
        - AssociatedObjectClass: Attachment
        - RepresentationTerm: Attachment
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
    id: Id | None = field(
        default=None,
        metadata={
            "name": "ID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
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
    latest_reply_date: LatestReplyDate | None = field(
        default=None,
        metadata={
            "name": "LatestReplyDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    latest_reply_time: LatestReplyTime | None = field(
        default=None,
        metadata={
            "name": "LatestReplyTime",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    description: tuple[Description, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Description",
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
    requestor_party: RequestorParty = field(
        metadata={
            "name": "RequestorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    responder_party: ResponderParty = field(
        metadata={
            "name": "ResponderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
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
    attachment: tuple[Attachment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Attachment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class Enquiry(EnquiryType):
    """
    A document sent by a requestor to a responder resquesting information
    about a particular business process.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Enquiry-2"
