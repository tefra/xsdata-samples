from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    BillingReference,
    ReceiverParty,
    SenderParty,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    CustomizationId,
    Id,
    Note,
    ProfileExecutionId,
    ProfileId,
    RequestDate,
    RequestTime,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:InvoiceStatusRequest-2"
)


@dataclass(frozen=True, kw_only=True)
class InvoiceStatusRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Invoice Status Request. Details
    - Definition: A document used to request the status of a previously
      issued Invoice.
    - ObjectClass: Invoice Status Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    request_date
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Request Date. Date
        - Definition: The date on which the sender of the Invoice Status
          Request requested a status update for the referenced invoice(s).
        - Cardinality: 1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Request Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    request_time
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Request Time. Time
        - Definition: The time at which the sender of the Invoice Status
          Request requested a status update for the referenced invoice(s).
        - Cardinality: 0..1
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Request Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Invoice Status Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice Status Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice Status Request. Sender_ Party. Party
        - Definition: The party sending this document.
        - Cardinality: 1
        - ObjectClass: Invoice Status Request
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice Status Request. Receiver_ Party.
          Party
        - Definition: The party receiving this document.
        - Cardinality: 1
        - ObjectClass: Invoice Status Request
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    billing_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Invoice Status Request. Billing Reference
        - Definition: A reference to the Invoice for which a status update
          is requested.
        - Cardinality: 1..n
        - ObjectClass: Invoice Status Request
        - PropertyTerm: Billing Reference
        - AssociatedObjectClass: Billing Reference
        - RepresentationTerm: Billing Reference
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
    request_date: RequestDate = field(
        metadata={
            "name": "RequestDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    request_time: RequestTime | None = field(
        default=None,
        metadata={
            "name": "RequestTime",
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
    billing_reference: tuple[BillingReference, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "BillingReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class InvoiceStatusRequest(InvoiceStatusRequestType):
    """
    A document used to request the status of a previously issued Invoice.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:InvoiceStatusRequest-2"
