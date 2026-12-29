from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CarrierParty,
    ConsignorParty,
    DocumentDistribution,
    DocumentReference,
    ExchangeRate,
    FreightForwarderParty,
    IssueLocation,
    ReceiverParty,
    SenderParty,
    Shipment,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    AdValoremIndicator,
    CarrierAssignedId,
    ConsolidatedIndicator,
    CustomizationId,
    DeclaredCarriageValueAmount,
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
    StatusCode,
    UblversionId,
    Uuid,
    VersionId,
    WaybillTypeCode,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:Waybill-2"


@dataclass(frozen=True, kw_only=True)
class WaybillType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Waybill. Details
    - Definition: A transport document describing a shipment It is issued
      by the party who undertakes to provide transportation services, or
      undertakes to arrange for their provision, to the party who gives
      instructions for the transportation services (shipper, consignor,
      etc.). It states the instructions for the beneficiary and may contain
      the details of the transportation, charges, and terms and conditions
      under which the transportation service is provided.
    - ObjectClass: Waybill
    - AlternativeBusinessTerms: Consignment Note

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. UBL Version Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Customization Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Profile Identifier. Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Waybill
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Master Waybill Number
    carrier_assigned_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Carrier Assigned_ Identifier.
          Identifier
        - Definition: An identifier (in the form of a reference number)
          assigned by a carrier or its agent to identify a specific
          shipment.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Carrier Assigned
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    version_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Version Identifier. Identifier
        - Definition: The version of this waybill.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Status Code. Code
        - Definition: The status of this waybill (draft, signed, approved,
          etc.), expressed as a code.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Status Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
        - Examples: Air Waybill , House Waybill
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Description. Text
        - Definition: Text describing the contents of the Waybill.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    shipping_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Shipping Order Identifier.
          Identifier
        - Definition: An identifier (in the form of a reference number) of
          the Shipping Order or Forwarding Instruction associated with this
          shipment.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Shipping Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    waybill_type_code
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Waybill Type Code. Code
        - Definition: The type of waybill (Bill of Laden, Airwaybill, CMR,
          House waybill, etc.) expressed as a code.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTerm: Waybill Type Code
        - RepresentationTerm: Code
        - DataType: Code. Type
    consolidated_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Consolidated_ Indicator. Indicator
        - Definition: An indicator of whether this waybill is consolidated
          from other waybills (true) or not (false).
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Consolidated
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    ad_valorem_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Ad Valorem_ Indicator. Indicator
        - Definition: A term used in commerce in reference to certain
          duties, called ad valorem duties, which are levied on commodities
          at certain rates per centum on their value.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Ad Valorem
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    declared_carriage_value_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Declared Carriage_ Value. Amount
        - Definition: Value declared by the shipper or his agent solely for
          the purpose of varying the carrier's level of liability from that
          provided in the contract of carriage in case of loss or damage to
          goods or delayed delivery.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Declared Carriage
        - PropertyTerm: Value
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    other_instruction
        - ComponentType: BBIE
        - DictionaryEntryName: Waybill. Other_ Instruction. Text
        - Definition: Other free-text instructions related to the shipment
          to the forwarders or carriers. This ought to be used only where
          such information cannot be represented in other structured
          information entities within the document.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTermQualifier: Other
        - PropertyTerm: Instruction
        - RepresentationTerm: Text
        - DataType: Text. Type
    issue_location
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Issue_ Location. Location
        - Definition: The location where this waybill was issued.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Issue
        - PropertyTerm: Location
        - AssociatedObjectClass: Location
        - RepresentationTerm: Location
    sender_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Sender_ Party. Party
        - Definition: The Party who sends this Waybill.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Sender
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    receiver_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Receiver_ Party. Party
        - Definition: The Party who receives this Waybill.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Receiver
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Consignor_ Party. Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consignor (WCO ID 71 and 72)
    carrier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Carrier_ Party. Party
        - Definition: The Party who provides the transport of goods between
          named points.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Carrier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Transport Company, Shipping Line, NVOCC,
          Airline, Haulier, Courier, Carrier (WCO ID 49 and 50)
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Freight Forwarder_ Party. Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Waybill
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consolidator (WCO ID 192 AND 193)
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Shipment
        - Definition: A description of the shipment.
        - Cardinality: 1
        - ObjectClass: Waybill
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Exchange Rate
        - Definition: Information about the rate of exchange (conversion)
          between two currencies.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Document Distribution
        - Definition: A list of interested parties to whom this document is
          distributed.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Waybill. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Waybill
        - PropertyTerm: Signature
        - AssociatedObjectClass: Signature
        - RepresentationTerm: Signature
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
    version_id: VersionId | None = field(
        default=None,
        metadata={
            "name": "VersionID",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    status_code: StatusCode | None = field(
        default=None,
        metadata={
            "name": "StatusCode",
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
    waybill_type_code: WaybillTypeCode | None = field(
        default=None,
        metadata={
            "name": "WaybillTypeCode",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    consolidated_indicator: ConsolidatedIndicator | None = field(
        default=None,
        metadata={
            "name": "ConsolidatedIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    ad_valorem_indicator: AdValoremIndicator | None = field(
        default=None,
        metadata={
            "name": "AdValoremIndicator",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    declared_carriage_value_amount: DeclaredCarriageValueAmount | None = field(
        default=None,
        metadata={
            "name": "DeclaredCarriageValueAmount",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    other_instruction: tuple[OtherInstruction, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "OtherInstruction",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2",
        },
    )
    issue_location: IssueLocation | None = field(
        default=None,
        metadata={
            "name": "IssueLocation",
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
    consignor_party: ConsignorParty | None = field(
        default=None,
        metadata={
            "name": "ConsignorParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    carrier_party: CarrierParty | None = field(
        default=None,
        metadata={
            "name": "CarrierParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    freight_forwarder_party: FreightForwarderParty | None = field(
        default=None,
        metadata={
            "name": "FreightForwarderParty",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    shipment: Shipment = field(
        metadata={
            "name": "Shipment",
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
    exchange_rate: tuple[ExchangeRate, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "ExchangeRate",
            "type": "Element",
            "namespace": "urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2",
        },
    )
    document_distribution: tuple[DocumentDistribution, ...] = field(
        default_factory=tuple,
        metadata={
            "name": "DocumentDistribution",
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


@dataclass(frozen=True, kw_only=True)
class Waybill(WaybillType):
    """
    A transport document describing a shipment It is issued by the party
    who undertakes to provide transportation services, or undertakes to
    arrange for their provision, to the party who gives instructions for
    the transportation services (shipper, consignor, etc.).

    It states the instructions for the beneficiary and may contain the
    details of the transportation, charges, and terms and conditions under
    which the transportation service is provided.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:Waybill-2"
