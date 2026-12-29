from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    AdditionalDocumentReference,
    AdditionalTransportationService,
    AtLocation,
    BillToParty,
    Consignment,
    FromLocation,
    MainTransportationService,
    PayeeParty,
    ReceiverParty,
    SenderParty,
    ServiceEndTimePeriod,
    ServiceStartTimePeriod,
    Signature,
    ToLocation,
    TransportContract,
    TransportExecutionPlanDocumentReference,
    TransportExecutionTerms,
    TransportServiceDescriptionDocumentReference,
    TransportServiceProviderParty,
    TransportServiceProviderResponseDeadlinePeriod,
    TransportUserParty,
)
from ..common.ubl_common_basic_components_2_5 import (
    CopyIndicator,
    CustomizationId,
    DocumentStatusCode,
    DocumentStatusReasonCode,
    DocumentStatusReasonDescription,
    Id,
    IssueDate,
    IssueTime,
    Note,
    ProfileExecutionId,
    ProfileId,
    TransportUserRemarks,
    UblversionId,
    Uuid,
    VersionId,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TransportExecutionPlanRequest-2"


@dataclass(frozen=True, kw_only=True)
class TransportExecutionPlanRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transport Execution Plan Request. Details
    - Definition: A document sent by a transport user to request a
      transport service from a transport service provider.
    - ObjectClass: Transport Execution Plan Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Version.
          Identifier
        - Definition: An identifier for the current version of the Transport
          Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Version
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 1.1
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Transport Document Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    document_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Document
          Status Code. Code
        - Definition: A code signifying the status of the Transport
          Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Document Status Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Document Status
        - DataType: Document Status_ Code. Type
    document_status_reason_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Document
          Status Reason Code. Code
        - Definition: A code signifying a reason associated with the status
          of the Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Document Status Reason Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    document_status_reason_description
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Document
          Status Reason Description. Text
        - Definition: A reason associated with the status of the Transport
          Execution Plan Request.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Document Status Reason Description
        - RepresentationTerm: Text
        - DataType: Text. Type
        - Examples: 123 Standard Chartered Tower
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    transport_user_remarks
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          User_ Remarks. Text
        - Definition: Remarks from the transport user regarding the
          transport operations referenced in the Transport Execution Plan
          Request.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport User
        - PropertyTerm: Remarks
        - RepresentationTerm: Text
        - DataType: Text. Type
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Sender_
          Party. Party
        - Definition: The Party who sends the Transport Execution Plan
          Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Receiver_
          Party. Party
        - Definition: The Party who receives the Transport Execution Plan
          Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_user_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          User_ Party. Party
        - Definition: The Party who requests the transport services
          referenced in the Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport User
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_service_provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          Service Provider_ Party. Party
        - Definition: The Party who provides the transport services
          referenced in the Transport Execution Plan Request.
        - Cardinality: 1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport Service Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    payee_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Payee_
          Party. Party
        - Definition: (Deprecated) The party that will pay for the transport
          service(s) referred to in a Transport Execution Plan.
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. Use
          BillToParty instead.
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Payee
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    bill_to_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Bill To_
          Party. Party
        - Definition: The Party that will receive the invoice for the
          transport service(s) referred to in the Transport Execution Plan.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Bill To
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    transport_execution_plan_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          Execution Plan_ Document Reference. Document Reference
        - Definition: A reference to an original Transport Execution Plan
          Document.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport Execution Plan
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    transport_service_description_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          Service Description_ Document Reference. Document Reference
        - Definition: A reference to the Transport Service Description,
          which is used by a transport service provider to announce
          transport services to transport users (buyers).
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport Service Description
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    additional_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Additional_
          Document Reference. Document Reference
        - Definition: A reference to an additional document associated with
          this document.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Additional
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    transport_contract
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport_
          Contract. Contract
        - Definition: A potential contract related to the Transport
          Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport
        - PropertyTerm: Contract
        - AssociatedObjectClass: Contract
        - RepresentationTerm: Contract
    transport_service_provider_response_deadline_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          Service Provider Response Deadline_ Period. Period
        - Definition: A deadline for a response from the Transport Service
          Provider to this Transport Execution Plan Request.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Transport Service Provider Response
          Deadline
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    main_transportation_service
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Main_
          Transportation Service. Transportation Service
        - Definition: A description of the main transportation service
          referenced in the Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Main
        - PropertyTerm: Transportation Service
        - AssociatedObjectClass: Transportation Service
        - RepresentationTerm: Transportation Service
    additional_transportation_service
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Additional_
          Transportation Service. Transportation Service
        - Definition: A description of an additional transportation service
          referenced in the Transport Execution Plan Request.
        - Cardinality: 0..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Additional
        - PropertyTerm: Transportation Service
        - AssociatedObjectClass: Transportation Service
        - RepresentationTerm: Transportation Service
    service_start_time_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Service
          Start Time_ Period. Period
        - Definition: The period within which the services referred to in
          the Transport Execution Plan Request must begin.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Service Start Time
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    service_end_time_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Service End
          Time_ Period. Period
        - Definition: The period during which the services referred to in
          the Transport Execution Plan Request must be completed.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: Service End Time
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    from_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. From_
          Location. Location
        - Definition: The location of origin of the transport service
          referenced in the Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: From
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    to_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. To_
          Location. Location
        - Definition: The destination location for the transport service
          referenced in the Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: To
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    at_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. At_
          Location. Location
        - Definition: The location of a transport service (e.g., terminal
          handling service) that does not require transport movement.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTermQualifier: At
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    transport_execution_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Transport
          Execution Terms
        - Definition: A description of terms and conditions related to the
          Transport Execution Plan Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Transport Execution Terms
        - AssociatedObjectClass: Transport Execution Terms
        - RepresentationTerm: Transport Execution Terms
    consignment
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Execution Plan Request. Consignment
        - Definition: A description of an identifiable collection of goods
          items to be transported between the consignor and the consignee.
          This information may be defined within a transport contract. A
          consignment may comprise more than one shipment (e.g., when
          consolidated by a freight forwarder).
        - Cardinality: 1..n
        - ObjectClass: Transport Execution Plan Request
        - PropertyTerm: Consignment
        - AssociatedObjectClass: Consignment
        - RepresentationTerm: Consignment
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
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
    document_status_code: DocumentStatusCode | None = field(
        default=None,
        metadata={
            "name": "DocumentStatusCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    document_status_reason_code: DocumentStatusReasonCode | None = field(
        default=None,
        metadata={
            "name": "DocumentStatusReasonCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    document_status_reason_description: tuple[
        DocumentStatusReasonDescription, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentStatusReasonDescription",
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
    transport_user_remarks: tuple[TransportUserRemarks, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportUserRemarks",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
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
    transport_user_party: TransportUserParty | None = field(
        default=None,
        metadata={
            "name": "TransportUserParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_service_provider_party: TransportServiceProviderParty = field(
        metadata={
            "name": "TransportServiceProviderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        }
    )
    payee_party: PayeeParty | None = field(
        default=None,
        metadata={
            "name": "PayeeParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    bill_to_party: BillToParty | None = field(
        default=None,
        metadata={
            "name": "BillToParty",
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
    transport_service_description_document_reference: (
        TransportServiceDescriptionDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TransportServiceDescriptionDocumentReference",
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
    transport_contract: TransportContract | None = field(
        default=None,
        metadata={
            "name": "TransportContract",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_service_provider_response_deadline_period: tuple[
        TransportServiceProviderResponseDeadlinePeriod, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportServiceProviderResponseDeadlinePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    main_transportation_service: MainTransportationService | None = field(
        default=None,
        metadata={
            "name": "MainTransportationService",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    additional_transportation_service: tuple[
        AdditionalTransportationService, ...
    ] = field(
        default_factory=tuple,
        metadata={
            "name": "AdditionalTransportationService",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    service_start_time_period: ServiceStartTimePeriod | None = field(
        default=None,
        metadata={
            "name": "ServiceStartTimePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    service_end_time_period: ServiceEndTimePeriod | None = field(
        default=None,
        metadata={
            "name": "ServiceEndTimePeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    from_location: FromLocation | None = field(
        default=None,
        metadata={
            "name": "FromLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    to_location: ToLocation | None = field(
        default=None,
        metadata={
            "name": "ToLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    at_location: AtLocation | None = field(
        default=None,
        metadata={
            "name": "AtLocation",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_execution_terms: TransportExecutionTerms | None = field(
        default=None,
        metadata={
            "name": "TransportExecutionTerms",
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
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportExecutionPlanRequest(TransportExecutionPlanRequestType):
    """
    A document sent by a transport user to request a transport service from
    a transport service provider.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportExecutionPlanRequest-2"
