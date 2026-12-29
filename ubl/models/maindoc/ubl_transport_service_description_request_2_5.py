from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    ReceiverParty,
    SenderParty,
    Signature,
    TransportationService,
    TransportServiceProviderParty,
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
    ServiceInformationPreferenceCode,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:TransportServiceDescriptionRequest-2"


@dataclass(frozen=True, kw_only=True)
class TransportServiceDescriptionRequestType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Transport Service Description Request. Details
    - Definition: A document requesting a Transport Service Description,
      sent from a party with a transport demand (transport user) to a party
      providing transport services (transport service provider).
    - ObjectClass: Transport Service Description Request

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. UBL
          Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request.
          Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request.
          Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request.
          Profile Execution Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request.
          Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    copy_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. Copy_
          Indicator. Indicator
        - Definition: (Deprecated) Indicates whether this document is a copy
          (true) or not (false).
        - Cardinality: 0..1
        - EndorsedCardinality: 0
        - EndorsedCardinalityRationale: Deprecated since UBL 2.5. No
          consensus of real use cases for this.
        - ObjectClass: Transport Service Description Request
        - PropertyTermQualifier: Copy
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. UUID.
          Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. Issue
          Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. Issue
          Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request. Note.
          Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    service_information_preference_code
        - ComponentType: BBIE
        - DictionaryEntryName: Transport Service Description Request.
          Service Information Preference Code. Code
        - Definition: A code signifying the category of service information
          requested to be provided in the Transport Service Description.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Service Information Preference Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description Request.
          Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Transport Service Description Request
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description Request.
          Sender_ Party. Party
        - Definition: The Party who sends the Transport Service Description
          Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description Request.
          Receiver_ Party. Party
        - Definition: The Party who receives the Transport Service
          Description Request.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transport_service_provider_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description Request.
          Transport Service Provider_ Party. Party
        - Definition: The Transport Service Provider.
        - Cardinality: 0..1
        - ObjectClass: Transport Service Description Request
        - PropertyTermQualifier: Transport Service Provider
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    transportation_service
        - ComponentType: ASBIE
        - DictionaryEntryName: Transport Service Description Request.
          Transportation Service
        - Definition: A transportation service about which information is
          requested.
        - Cardinality: 1..n
        - ObjectClass: Transport Service Description Request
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
    issue_date: IssueDate = field(
        metadata={
            "name": "IssueDate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        }
    )
    issue_time: IssueTime = field(
        metadata={
            "name": "IssueTime",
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
    service_information_preference_code: (
        ServiceInformationPreferenceCode | None
    ) = field(
        default=None,
        metadata={
            "name": "ServiceInformationPreferenceCode",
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
    transportation_service: tuple[TransportationService, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "TransportationService",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
            "min_occurs": 1,
        },
    )


@dataclass(frozen=True, kw_only=True)
class TransportServiceDescriptionRequest(
    TransportServiceDescriptionRequestType
):
    """
    A document requesting a Transport Service Description, sent from a
    party with a transport demand (transport user) to a party providing
    transport services (transport service provider).
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:TransportServiceDescriptionRequest-2"
