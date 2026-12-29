from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BuyerCustomerParty,
    EventComment,
    MiscellaneousEvent,
    OriginalDocumentReference,
    Period,
    PromotionalEvent,
    ReceiverParty,
    SellerSupplierParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    BuyerEventId,
    CopyIndicator,
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    RetailEventName,
    RetailEventStatusCode,
    SellerEventId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:RetailEvent-2"


@dataclass(frozen=True, kw_only=True)
class RetailEventType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Retail Event. Details
    - Definition: A document used to specify basic information about retail
      events (such as promotions, product introductions, and community or
      environmental events) that affect supply or demand.
    - ObjectClass: Retail Event
    - AlternativeBusinessTerms: Event

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Retail Event
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Retail Event Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Retail Event Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Retail Event
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    retail_event_name
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Retail Event Name. Name
        - Definition: A title, theme, slogan, or other identifier for the
          event for use by trading partners.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Retail Event Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    retail_event_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Retail Event Status Code. Code
        - Definition: Describes the logical state of the discrete activity
          affecting supply or demand in the supply chain
        - Cardinality: 1
        - ObjectClass: Retail Event
        - PropertyTerm: Retail Event Status Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    seller_event_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Seller Event Identifier.
          Identifier
        - Definition: An event tracking identifier assigned by the seller.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Seller Event Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    buyer_event_id
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Buyer Event Identifier.
          Identifier
        - Definition: An event tracking identifier assigned by the buyer.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Buyer Event Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Retail Event. Description. Text
        - Definition: Definition of the discrete activity affecting supply
          or demand in the supply chain
        - Cardinality: 0..n
        - ObjectClass: Retail Event
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    period
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Period
        - Definition: The period during which the event takes place.
        - Cardinality: 1
        - ObjectClass: Retail Event
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    original_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Original_ Document Reference.
          Document Reference
        - Definition: A reference to a Forecast document associated with
          this event.
        - Cardinality: 0..n
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Original
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Retail Event
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Sender_ Party. Party
        - Definition: The Party who sends this Retail Event.
        - Cardinality: 1
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Receiver_ Party. Party
        - Definition: The Party who receives this Retail Event.
        - Cardinality: 1
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Buyer_ Customer Party. Customer
          Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    event_comment
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Event Comment
        - Definition: A comment regarding the event.
        - Cardinality: 0..n
        - ObjectClass: Retail Event
        - PropertyTerm: Event Comment
        - AssociatedObjectClass: Event Comment
        - RepresentationTerm: Event Comment
    promotional_event
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Promotional Event
        - Definition: The description of a promotional event associated with
          this event.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Promotional Event
        - AssociatedObjectClass: Promotional Event
        - RepresentationTerm: Promotional Event
    miscellaneous_event
        - ComponentType: ASBIE
        - DictionaryEntryName: Retail Event. Miscellaneous Event
        - Definition: A miscellaneous event associated with this event.
        - Cardinality: 0..1
        - ObjectClass: Retail Event
        - PropertyTerm: Miscellaneous Event
        - AssociatedObjectClass: Miscellaneous Event
        - RepresentationTerm: Miscellaneous Event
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
    retail_event_name: RetailEventName | None = field(
        default=None,
        metadata={
            "name": "RetailEventName",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    retail_event_status_code: RetailEventStatusCode = field(
        metadata={
            "name": "RetailEventStatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    seller_event_id: SellerEventId | None = field(
        default=None,
        metadata={
            "name": "SellerEventID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    buyer_event_id: BuyerEventId | None = field(
        default=None,
        metadata={
            "name": "BuyerEventID",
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
    period: Period = field(
        metadata={
            "name": "Period",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    original_document_reference: tuple[OriginalDocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OriginalDocumentReference",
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
    sender_party: SenderParty = field(
        metadata={
            "name": "SenderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    receiver_party: ReceiverParty = field(
        metadata={
            "name": "ReceiverParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    buyer_customer_party: BuyerCustomerParty | None = field(
        default=None,
        metadata={
            "name": "BuyerCustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    seller_supplier_party: SellerSupplierParty | None = field(
        default=None,
        metadata={
            "name": "SellerSupplierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    event_comment: tuple[EventComment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "EventComment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    promotional_event: PromotionalEvent | None = field(
        default=None,
        metadata={
            "name": "PromotionalEvent",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    miscellaneous_event: MiscellaneousEvent | None = field(
        default=None,
        metadata={
            "name": "MiscellaneousEvent",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class RetailEvent(RetailEventType):
    """
    A document used to specify basic information about retail events (such
    as promotions, product introductions, and community or environmental
    events) that affect supply or demand.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:RetailEvent-2"
        )
