from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    Consignment,
    DocumentReference,
    ReceiverParty,
    RequestedStatusLocation,
    RequestedStatusPeriod,
    SenderParty,
    Signature,
    TransportExecutionPlanDocumentReference,
)
from ..common.ubl_common_basic_components_2_5 import (
    CarrierAssignedId,
    CustomizationId,
    Description,
    Id,
    IssueDate,
    IssueTime,
    Name,
    Note,
    OtherInstruction,
    ProfileExecutionId,
    ProfileId,
    ShippingOrderId,
    TransportationStatusTypeCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TransportationStatusRequest-2"


@dataclass(frozen=True, kw_only=True)
class TransportationStatusRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transportation Status Request. Details
    - Definition: A document requesting a Transportation Status report.
    - ObjectClass: Transportation Status Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    carrier_assigned_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Carrier
          Assigned_ Identifier. Identifier
        - Definition: A reference number assigned by a carrier or its agent
          to identify a specific shipment, such as a booking reference
          number when cargo space is reserved prior to loading.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Carrier Assigned
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Description.
          Text
        - Definition: A textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    shipping_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Shipping Order
          Identifier. Identifier
        - Definition: A reference number for a shipping order.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Shipping Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    other_instruction
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Other_
          Instruction. Text
        - Definition: An instruction regarding this message.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Other
        - PropertyTerm: Instruction
        - RepresentationTerm: Text
        - DataType: Text. Type
    transportation_status_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status Request. Transportation
          Status Type Code. Code
        - Definition: A code signifying the type of status requested in a
          Transportation Status document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Transportation Status Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Sender_ Party.
          Party
        - Definition: The Party who sends this Document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Receiver_
          Party. Party
        - Definition: The Party who receives this Document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_execution_plan_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Transport
          Execution Plan_ Document Reference. Document Reference
        - Definition: A reference to the Transport Execution Plan associated
          with the transport service for which status is requested.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Transport Execution Plan
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    consignment
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Consignment
        - Definition: A consignment regarding which status is requested.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Consignment
        - AssociatedObjectClass: Consignment
        - RepresentationTerm: Consignment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Document
          Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    requested_status_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Requested
          Status_ Location. Location
        - Definition: A location for which status is requested.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Requested Status
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    requested_status_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status Request. Requested
          Status_ Period. Period
        - Definition: A period for which status is requested.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status Request
        - PropertyTermQualifier: Requested Status
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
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
    carrier_assigned_id: CarrierAssignedId | None = field(
        default=None,
        metadata={
            "name": "CarrierAssignedID",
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
    name: Name | None = field(
        default=None,
        metadata={
            "name": "Name",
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
    note: tuple[Note, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Note",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    shipping_order_id: ShippingOrderId | None = field(
        default=None,
        metadata={
            "name": "ShippingOrderID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    other_instruction: OtherInstruction | None = field(
        default=None,
        metadata={
            "name": "OtherInstruction",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    transportation_status_type_code: TransportationStatusTypeCode | None = (
        field(
            default=None,
            metadata={
                "name": "TransportationStatusTypeCode",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
            },
        )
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
    transport_execution_plan_document_reference: (
        TransportExecutionPlanDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TransportExecutionPlanDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    consignment: tuple[Consignment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Consignment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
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
    requested_status_location: tuple[RequestedStatusLocation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RequestedStatusLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    requested_status_period: tuple[RequestedStatusPeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "RequestedStatusPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportationStatusRequest(TransportationStatusRequestType):
    """
    A document requesting a Transportation Status report.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportationStatusRequest-2"
