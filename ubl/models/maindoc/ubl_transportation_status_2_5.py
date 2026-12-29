from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    Consignment,
    DocumentReference,
    ReceiverParty,
    SenderParty,
    Signature,
    StatusLocation,
    StatusPeriod,
    TransportationStatusRequestDocumentReference,
    TransportEvent,
    TransportExecutionPlanDocumentReference,
    UpdatedDeliveryTransportEvent,
    UpdatedPickupTransportEvent,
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
    TransportExecutionStatusCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:TransportationStatus-2"
)


@dataclass(frozen=True, kw_only=True)
class TransportationStatusType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transportation Status. Details
    - Definition: A document to circulate reports of transportation status
      or changes in status (events) among a group of participants.
    - ObjectClass: Transportation Status

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transportation Status
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    carrier_assigned_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Carrier Assigned_
          Identifier. Identifier
        - Definition: A reference number assigned by a carrier or its agent
          to identify a specific shipment, such as a booking reference
          number when cargo space is reserved prior to loading.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Carrier Assigned
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Description. Text
        - Definition: A textual description of transportation status.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    shipping_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Shipping Order
          Identifier. Identifier
        - Definition: A reference number for a shipping order.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Shipping Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    other_instruction
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Other_ Instruction.
          Text
        - Definition: An instruction regarding this message.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Other
        - PropertyTerm: Instruction
        - RepresentationTerm: Text
        - DataType: Text. Type
    transportation_status_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Transportation Status
          Type Code. Code
        - Definition: A code signifying the type of status provided in a
          Transportation Status document.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Transportation Status Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    transport_execution_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transportation Status. Transport Execution
          Status Code. Code
        - Definition: A code signifying the overall status of transport
          service execution.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTerm: Transport Execution Status Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    consignment
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Consignment
        - Definition: A consignment associated with this Transportation
          Status report.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Consignment
        - AssociatedObjectClass: Consignment
        - RepresentationTerm: Consignment
    transport_event
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Transport Event
        - Definition: Any additional events associated with this
          Transportation Status report that are not defined elsewhere in
          this document.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Transport Event
        - AssociatedObjectClass: Transport Event
        - RepresentationTerm: Transport Event
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Sender_ Party. Party
        - Definition: The Party who sends this Transportation Status Report.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Receiver_ Party. Party
        - Definition: The Party who receives this Transportation Status
          Report.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transportation_status_request_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Transportation Status
          Request_ Document Reference. Document Reference
        - Definition: A reference to the Transportation Status Request to
          which this report is a response.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Transportation Status Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    transport_execution_plan_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Transport Execution
          Plan_ Document Reference. Document Reference
        - Definition: A reference to the Transport Execution Plan associated
          with the transport service whose status is being reported.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Transport Execution Plan
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    updated_pickup_transport_event
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Updated Pickup_
          Transport Event. Transport Event
        - Definition: Update of the original plan regarding a pickup of
          goods.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Updated Pickup
        - PropertyTerm: Transport Event
        - AssociatedObjectClass: Transport Event
        - RepresentationTerm: Transport Event
    updated_delivery_transport_event
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Updated Delivery_
          Transport Event. Transport Event
        - Definition: Update of the original plan regarding a delivery.
        - Cardinality: 0..1
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Updated Delivery
        - PropertyTerm: Transport Event
        - AssociatedObjectClass: Transport Event
        - RepresentationTerm: Transport Event
    status_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Status_ Location.
          Location
        - Definition: Locations associated with this Transportation Status
          report.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Status
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    status_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transportation Status. Status_ Period. Period
        - Definition: A period for which status is provided.
        - Cardinality: 0..n
        - ObjectClass: Transportation Status
        - PropertyTermQualifier: Status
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
    transport_execution_status_code: TransportExecutionStatusCode | None = (
        field(
            default=None,
            metadata={
                "name": "TransportExecutionStatusCode",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
            },
        )
    )
    consignment: tuple[Consignment, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "Consignment",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_event: tuple[TransportEvent, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportEvent",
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
    transportation_status_request_document_reference: (
        TransportationStatusRequestDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TransportationStatusRequestDocumentReference",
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
    updated_pickup_transport_event: UpdatedPickupTransportEvent | None = field(
        default=None,
        metadata={
            "name": "UpdatedPickupTransportEvent",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    updated_delivery_transport_event: UpdatedDeliveryTransportEvent | None = (
        field(
            default=None,
            metadata={
                "name": "UpdatedDeliveryTransportEvent",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    status_location: tuple[StatusLocation, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "StatusLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    status_period: tuple[StatusPeriod, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "StatusPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportationStatus(TransportationStatusType):
    """
    A document to circulate reports of transportation status or changes in
    status (events) among a group of participants.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportationStatus-2"
