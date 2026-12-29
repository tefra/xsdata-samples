from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    CustomerParty,
    MainOnAccountPayment,
    ParentDocumentReference,
    ReceiverParty,
    SenderParty,
    Signature,
    SubscriberConsumption,
    SubscriberParty,
)
from ..common.ubl_common_basic_components_2_5 import (
    AccountingCost,
    AccountingCostCode,
    CopyIndicator,
    CustomizationId,
    DocumentCurrencyCode,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    UblversionId,
    UtilityStatementTypeCode,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:UtilityStatement-2"
)


@dataclass(frozen=True, kw_only=True)
class UtilityStatementType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Utility Statement. Details
    - Definition: A supplement to an Invoice or Credit Note, containing
      information on the consumption of services provided by utility
      suppliers to private and public customers, including electricity,
      gas, water, and telephone services.
    - ObjectClass: Utility Statement

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: OIOUBL-2.02
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: Reference-Utility-1.0
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 61014906x-1
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Copy_ Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 9756b4d0-8815-1029-857a-e388fe63f499
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - Examples: 2007-12-12
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
        - Examples: 12:32:56
    utility_statement_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Utility Statement Type
          Code. Code
        - Definition: A code signifying the type of Utility Statement.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTerm: Utility Statement Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: Electricity
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Utility Statement
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: Concerning account remark
    document_currency_code
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Document_ Currency Code.
          Code
        - Definition: A code signifying the default currency for this
          document.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Document
        - PropertyTerm: Currency Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Currency
        - DataType: Currency_ Code. Type
    accounting_cost_code
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Accounting Cost Code. Code
        - Definition: The buyer's accounting cost code, applied to the
          UtilityStatement.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Accounting Cost Code
        - RepresentationTerm: Code
        - DataType: Code. Type
        - Examples: 5050.0
    accounting_cost
        - ComponentType: BBIE
        - DictionaryEntryName: Utility Statement. Accounting Cost. Text
        - Definition: The buyer's accounting cost code, applied to the
          UtilityStatement, expressed as text.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Accounting Cost
        - RepresentationTerm: Text
        - DataType: Text. Type
    parent_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Parent_ Document
          Reference. Document Reference
        - Definition: A reference to the parent Invoice or Credit Note.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Parent
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Additional_ Document
          Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Utility Statement
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Sender_ Party. Party
        - Definition: The Party who sends this Utility Statement.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Receiver_ Party. Party
        - Definition: The Party who receives this Utility Statement.
        - Cardinality: 1
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    customer_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Customer Party
        - Definition: The buyer, if different from the receiver of the
          document.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTerm: Customer Party
        - AssociatedObjectClass: Customer Party
        - RepresentationTerm: Customer Party
    subscriber_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Subscriber_ Party. Party
        - Definition: The Party that is the subscriber of the utility.
        - Cardinality: 0..1
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Subscriber
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    main_on_account_payment
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Main_ On Account Payment.
          On Account Payment
        - Definition: A payment on an account.
        - Cardinality: 0..n
        - ObjectClass: Utility Statement
        - PropertyTermQualifier: Main
        - PropertyTerm: On Account Payment
        - AssociatedObjectClass: On Account Payment
        - RepresentationTerm: On Account Payment
    subscriber_consumption
        - ComponentType: ASBIE
        - DictionaryEntryName: Utility Statement. Subscriber Consumption
        - Definition: A utility statement for a particular consumption
          point.
        - Cardinality: 0..n
        - ObjectClass: Utility Statement
        - PropertyTerm: Subscriber Consumption
        - AssociatedObjectClass: Subscriber Consumption
        - RepresentationTerm: Subscriber Consumption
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
    utility_statement_type_code: UtilityStatementTypeCode = field(
        metadata={
            "name": "UtilityStatementTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    document_currency_code: DocumentCurrencyCode = field(
        metadata={
            "name": "DocumentCurrencyCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    accounting_cost_code: AccountingCostCode | None = field(
        default=None,
        metadata={
            "name": "AccountingCostCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    accounting_cost: AccountingCost | None = field(
        default=None,
        metadata={
            "name": "AccountingCost",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    parent_document_reference: ParentDocumentReference = field(
        metadata={
            "name": "ParentDocumentReference",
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
    customer_party: CustomerParty | None = field(
        default=None,
        metadata={
            "name": "CustomerParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    subscriber_party: SubscriberParty | None = field(
        default=None,
        metadata={
            "name": "SubscriberParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    main_on_account_payment: tuple[MainOnAccountPayment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "MainOnAccountPayment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    subscriber_consumption: tuple[SubscriberConsumption, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "SubscriberConsumption",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class UtilityStatement(UtilityStatementType):
    """
    A supplement to an Invoice or Credit Note, containing information on
    the consumption of services provided by utility suppliers to private
    and public customers, including electricity, gas, water, and telephone
    services.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:UtilityStatement-2"
        )
