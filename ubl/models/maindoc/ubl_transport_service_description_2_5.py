from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ReceiverParty,
    SenderParty,
    ServiceChargePaymentTerms,
    Signature,
    TransportationService,
    TransportServiceDescriptionRequestDocumentReference,
    TransportServiceProviderParty,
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
    ResponseCode,
    ServiceName,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TransportServiceDescription-2"


@dataclass(frozen=True, kw_only=True)
class TransportServiceDescriptionType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transport Service Description. Details
    - Definition: A document sent by a transport service provider to
      announce the availability of a transport service.
    - ObjectClass: Transport Service Description

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Profile
          Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Profile
          Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Issue Date.
          Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Issue Time.
          Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transport Service Description
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    service_name
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Service Name.
          Name
        - Definition: A name, assigned by the Transport Service Provider,
          for the service being announced.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Service Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    response_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description. Response Code.
          Code
        - Definition: A code signifying a response related to the Transport
          Service Description.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTerm: Response Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transport Service Description
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Sender_ Party.
          Party
        - Definition: The Party who sends the Transport Service Description.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Receiver_
          Party. Party
        - Definition: The Party who receives the Transport Service
          Description.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_service_description_request_document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Transport
          Service Description Request_ Document Reference. Document
          Reference
        - Definition: A Transport Service Description Request to which this
          Transport Service Description is a response.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Transport Service Description Request
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    transport_service_provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Transport
          Service Provider_ Party. Party
        - Definition: The Transport Service Provider.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Transport Service Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    service_charge_payment_terms
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Service
          Charge_ Payment Terms. Payment Terms
        - Definition: The terms of payment under which the transport service
          would be provided.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Service Charge
        - PropertyTerm: Payment Terms
        - AssociatedObjectClass: Payment Terms
        - RepresentationTerm: Payment Terms
    validity_period
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Validity_
          Period. Period
        - Definition: A period during which this Transport Service
          Description is valid.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description
        - PropertyTermQualifier: Validity
        - PropertyTerm: Period
        - AssociatedObjectClass: Period
        - RepresentationTerm: Period
    transportation_service
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description. Transportation
          Service
        - Definition: A transportation service announced in this Transport
          Service Description.
        - Cardinality: 0..n
        - ObjectClass: Transport Service Description
        - PropertyTerm: Transportation Service
        - AssociatedObjectClass: Transportation Service
        - RepresentationTerm: Transportation Service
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
    service_name: ServiceName | None = field(
        default=None,
        metadata={
            "name": "ServiceName",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    response_code: ResponseCode | None = field(
        default=None,
        metadata={
            "name": "ResponseCode",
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
    transport_service_description_request_document_reference: (
        TransportServiceDescriptionRequestDocumentReference | None
    ) = field(
        default=None,
        metadata={
            "name": "TransportServiceDescriptionRequestDocumentReference",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transport_service_provider_party: TransportServiceProviderParty | None = (
        field(
            default=None,
            metadata={
                "name": "TransportServiceProviderParty",
                "type": "Element",
                "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            },
        )
    )
    service_charge_payment_terms: ServiceChargePaymentTerms | None = field(
        default=None,
        metadata={
            "name": "ServiceChargePaymentTerms",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    validity_period: ValidityPeriod | None = field(
        default=None,
        metadata={
            "name": "ValidityPeriod",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    transportation_service: tuple[TransportationService, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportationService",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportServiceDescription(TransportServiceDescriptionType):
    """
    A document sent by a transport service provider to announce the
    availability of a transport service.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportServiceDescription-2"
