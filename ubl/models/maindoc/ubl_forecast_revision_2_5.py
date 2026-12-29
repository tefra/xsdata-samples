from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BuyerCustomerParty,
    ForecastPeriod,
    ForecastRevisionLine,
    OriginalDocumentReference,
    ReceiverParty,
    SellerSupplierParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    PurposeCode,
    RevisionStatusCode,
    SequenceNumberId,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ForecastRevision-2"
)


@dataclass(frozen=True, kw_only=True)
class ForecastRevisionType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Forecast Revision. Details
    - Definition: A document used to revise a Forecast.
    - ObjectClass: Forecast Revision
    - AlternativeBusinessTerms: Forecast Revision

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Forecast Revision Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Forecast Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Forecast Revision
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    sequence_number_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Sequence Number.
          Identifier
        - Definition: A sequence number, to ensure the proper sequencing of
          revisions.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Sequence Number
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    revision_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Revision_ Status Code.
          Code
        - Definition: Indicates the revision status of this Forecast
          Revision.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Revision
        - PropertyTerm: Status Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    purpose_code
        - ComponentType: BBIE
        - DictionaryEntryName: Forecast Revision. Purpose Code. Code
        - Definition: Indicates the purpose of the revision.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTerm: Purpose Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    forecast_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Forecast_ Period. Period
        - Definition: The period to which the Forecast applies.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Forecast
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    original_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Original_ Document
          Reference. Document Reference
        - Definition: The Forecast document being revised.
        - Cardinality: 0..n
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Original
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Forecast Revision
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Sender_ Party. Party
        - Definition: The Party who sends this Forecast Revision.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Receiver_ Party. Party
        - Definition: The Party who receives this Forecast Revision.
        - Cardinality: 1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Forecast Revision
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    forecast_revision_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Forecast Revision. Forecast Revision Line
        - Definition: A line that revises a line in the Forecast.
        - Cardinality: 1..n
        - ObjectClass: Forecast Revision
        - PropertyTerm: Forecast Revision Line
        - AssociatedObjectClass: Forecast Revision Line
        - RepresentationTerm: Forecast Revision Line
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
    sequence_number_id: SequenceNumberId = field(
        metadata={
            "name": "SequenceNumberID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    revision_status_code: RevisionStatusCode | None = field(
        default=None,
        metadata={
            "name": "RevisionStatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    purpose_code: PurposeCode | None = field(
        default=None,
        metadata={
            "name": "PurposeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    forecast_period: ForecastPeriod = field(
        metadata={
            "name": "ForecastPeriod",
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
    forecast_revision_line: tuple[ForecastRevisionLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ForecastRevisionLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class ForecastRevision(ForecastRevisionType):
    """
    A document used to revise a Forecast.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:ForecastRevision-2"
        )
