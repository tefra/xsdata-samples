from __future__ import annotations

from dataclasses import dataclass, field

from ..common.ubl_common_aggregate_components_2_5 import (
    CarrierParty,
    ConsignorParty,
    DocumentDistribution,
    DocumentReference,
    ExchangeRate,
    FreightForwarderParty,
    Shipment,
    Signature,
)
from ..common.ubl_common_basic_components_2_5 import (
    AdValoremIndicator,
    CarrierAssignedId,
    CustomizationId,
    DeclaredCarriageValueAmount,
    Description,
    DocumentStatusCode,
    Id,
    IssueDate,
    IssueTime,
    Name,
    Note,
    OtherInstruction,
    ProfileExecutionId,
    ProfileId,
    ShippingOrderId,
    ToOrderIndicator,
    UblversionId,
    Uuid,
)
from ..common.ubl_common_extension_components_2_5 import Ublextensions

__NAMESPACE__ = "urn:oasis:names:specification:ubl:schema:xsd:BillOfLading-2"


@dataclass(frozen=True, kw_only=True)
class BillOfLadingType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Bill Of Lading. Details
    - Definition: A document issued by the party who acts as an agent for a
      transportation carrier or other agents to the party who gives
      instructions for the transportation services (shipper, consignor,
      etc.) stating the details of the transportation, charges, and terms
      and conditions under which the transportation service is provided.
      The party issuing this document does not necessarily provide the
      physical transportation service. The information in the Bill of
      Lading corresponds to the information on the Forwarding Instructions.
      It is used for any mode of transport. A Bill of Lading can serve as a
      contractual document between the parties for the transportation
      service. The document evidences a contract of carriage by sea and the
      acceptance of responsibility for the goods by the carrier, by which
      the carrier undertakes to deliver the goods against surrender of the
      document. A provision in the document that the goods are to be
      delivered to the order of a named person, or to order, or to bearer,
      constitutes such an undertaking.
    - ObjectClass: Bill Of Lading
    - AlternativeBusinessTerms: House Bill of Landing, Master Bill, Bill

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. UBL Version Identifier.
          Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Customization Identifier.
          Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Profile Execution Identifier.
          Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Bill of Lading Number
    carrier_assigned_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Carrier Assigned_ Identifier.
          Identifier
        - Definition: Reference number (such as a booking reference number)
          assigned by a carrier or its agent to identify a specific shipment
          when cargo space is reserved prior to loading.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Carrier Assigned
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Booking Reference Number
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
        - AlternativeBusinessTerms: Transport Document Date
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
        - Examples: House Bill , Consolidated Bill of Lading , Proforma ,
          Sea Waybill
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Document Status Code. Code
        - Definition: A code signifying the status of the Bill Of Lading
          (revision, replacement, etc.).
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Document Status Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Document Status
        - DataType: Document Status_ Code. Type
    shipping_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Shipping Order Identifier.
          Identifier
        - Definition: Reference number to identify a Shipping Order or
          Forwarding Instruction.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Shipping Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - AlternativeBusinessTerms: Freight forwarding instruction, Shippers
          letter of instruction
    to_order_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. To Order_ Indicator.
          Indicator
        - Definition: Indicates whether the transport document is consigned
          to order.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: To Order
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    ad_valorem_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Ad Valorem_ Indicator.
          Indicator
        - Definition: A term used in commerce in reference to certain
          duties, called ad valorem duties, which are levied on commodities
          at certain rates per centum on their value.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Ad Valorem
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    declared_carriage_value_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Declared Carriage_ Value.
          Amount
        - Definition: Value declared by the shipper or his agent solely for
          the purpose of varying the carrier's level of liability from that
          provided in the contract of carriage in case of loss or damage to
          goods or delayed delivery.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Declared Carriage
        - PropertyTerm: Value
        - RepresentationTerm: Amount
        - DataType: Amount. Type
        - AlternativeBusinessTerms: Interest in Delivery
    other_instruction
        - ComponentType: BBIE
        - DictionaryEntryName: Bill Of Lading. Other_ Instruction. Text
        - Definition: Other free-text instructions to the forwarders or
          carriers related to the shipment. This element ought to be used
          only where such information cannot be represented in other
          structured information entities within the document.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Other
        - PropertyTerm: Instruction
        - RepresentationTerm: Text
        - DataType: Text. Type
        - AlternativeBusinessTerms: Bill of Lading Remark
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Consignor_ Party. Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consignor (WCO ID 71 and 72)
    carrier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Carrier_ Party. Party
        - Definition: The Party who provides the transport of goods between
          named points.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Carrier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Transport Company, Shipping Line, NVOCC,
          Airline, Haulier, Courier, Carrier (WCO ID 49 and 50)
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Freight Forwarder_ Party.
          Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consolidator (WCO ID 192 AND 193)
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Shipment
        - Definition: An identifiable collection of one or more goods items
          to be transported between the seller party and the buyer party.
        - Cardinality: 0..1
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Exchange Rate
        - Definition: Information that directly relates to the rate of
          exchange (conversion) between two currencies.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Document Distribution
        - Definition: A list of interested parties to whom this document is
          distributed.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Bill Of Lading. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Bill Of Lading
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
    document_status_code: DocumentStatusCode | None = field(
        default=None,
        metadata={
            "name": "DocumentStatusCode",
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
    to_order_indicator: ToOrderIndicator | None = field(
        default=None,
        metadata={
            "name": "ToOrderIndicator",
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
    shipment: Shipment | None = field(
        default=None,
        metadata={
            "name": "Shipment",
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
class BillOfLading(BillOfLadingType):
    """
    A document issued by the party who acts as an agent for a
    transportation carrier or other agents to the party who gives
    instructions for the transportation services (shipper, consignor, etc.)
    stating the details of the transportation, charges, and terms and
    conditions under which the transportation service is provided.

    The party issuing this document does not necessarily provide the
    physical transportation service. The information in the Bill of Lading
    corresponds to the information on the Forwarding Instructions. It is
    used for any mode of transport. A Bill of Lading can serve as a
    contractual document between the parties for the transportation
    service. The document evidences a contract of carriage by sea and the
    acceptance of responsibility for the goods by the carrier, by which the
    carrier undertakes to deliver the goods against surrender of the
    document. A provision in the document that the goods are to be
    delivered to the order of a named person, or to order, or to bearer,
    constitutes such an undertaking.
    """

    class Meta:
        namespace = (
            "urn:oasis:names:specification:ubl:schema:xsd:BillOfLading-2"
        )
