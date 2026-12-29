from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BuyerCustomerParty,
    DocumentReference,
    ExceptionCriteriaLine,
    ReceiverParty,
    SellerSupplierParty,
    SenderParty,
    Signature,
    ValidityPeriod,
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
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ExceptionCriteria-2"
)


@dataclass(frozen=True, kw_only=True)
class ExceptionCriteriaType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Exception Criteria. Details
    - Definition: A document used to specify the thresholds for forecast
      variance, product activity, and performance history beyond which
      exceptions will be triggered.
    - ObjectClass: Exception Criteria
    - AlternativeBusinessTerms: Exception Criteria

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Exception Criteria Number
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Copy_ Indicator.
          Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Exception Criteria Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Exception Criteria
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Exception Criteria. Version. Identifier
        - Definition: Identifies the current version of this document.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Validity_ Period. Period
        - Definition: The period of time during which the Exception Criteria
          is valid.
        - Cardinality: 1
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Exception Criteria
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Exception Criteria
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Sender_ Party. Party
        - Definition: The Party who sends this Document.
        - Cardinality: 1
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Receiver_ Party. Party
        - Definition: The Party who receives this Document.
        - Cardinality: 1
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    buyer_customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Buyer_ Customer Party.
          Customer Party
        - Definition: The buyer.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Buyer
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    seller_supplier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Seller_ Supplier Party.
          Supplier Party
        - Definition: The seller.
        - Cardinality: 0..1
        - ObjectClass: Exception Criteria
        - PropertyTermQualifier: Seller
        - PropertyTerm: Supplier Party
        - AssociatedObjectClass: Supplier Party
        - RepresentationTerm: Supplier Party
    exception_criteria_line
        - ComponentType: ASBIE
        - DictionaryEntryName: Exception Criteria. Exception Criteria Line
        - Definition: A document used to specify the thresholds for forecast
          variance, product activity, and performance history beyond which
          exceptions will be triggered.
        - Cardinality: 1..n
        - ObjectClass: Exception Criteria
        - PropertyTerm: Exception Criteria Line
        - AssociatedObjectClass: Exception Criteria Line
        - RepresentationTerm: Exception Criteria Line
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    validity_period: ValidityPeriod = field(
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    document_reference: tuple[DocumentReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentReference",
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
    exception_criteria_line: tuple[ExceptionCriteriaLine, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ExceptionCriteriaLine",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class ExceptionCriteria(ExceptionCriteriaType):
    """
    A document used to specify the thresholds for forecast variance,
    product activity, and performance history beyond which exceptions will
    be triggered.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:ExceptionCriteria-2"
        )
