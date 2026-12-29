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

__NAMESPACE__ = (
    "urn:oasis:names:specification:ubl:schema:xsd:ForwardingInstructions-2"
)


@dataclass(frozen=True, kw_only=True)
class ForwardingInstructionsType:
    """
    - ComponentType: ABIE
    - DictionaryEntryName: Forwarding Instructions. Details
    - Definition: A document issued to a forwarder, giving instructions
      regarding the action to be taken for the forwarding of goods
      described therein. Forwarding Instructions is used by any party who
      gives instructions for the transportation services required for a
      consignment of goods to any party who is contracted to provide the
      transportation services. The parties who issue this document are
      commonly referred to as the shipper or consignor, while the parties
      who receive this document are forwarders, carriers, shipping agents,
      etc. This document may also be issued by a forwarder or shipping
      agent in its capacity as a shipper. This document can be used to
      arrange for the transportation (1) of different types of goods or
      cargoes; (2) whether containerized or non-containerized; (3) through
      different modes of transport including multi-modal; and (4) from any
      origin to any destination.
    - ObjectClass: Forwarding Instructions
    - AlternativeBusinessTerms: Forwarding Instruction, Freight Forwarding
      Instruction, Shippers Letter of Instruction, Shipper's Letter of
      Instruction, Shipping Instruction

    Parameters
    ----------
    ublextensions
        A container for extensions foreign to the document.
    ublversion_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. UBL Version
          Identifier. Identifier
        - Definition: Identifies the earliest version of the UBL 2 schema
          for this document type that defines all of the elements that might
          be encountered in the current instance.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: UBL Version Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: 2.0.5
    customization_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Customization
          Identifier. Identifier
        - Definition: Identifies a user-defined customization of UBL for a
          specific use.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Customization Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: NES
    profile_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Profile Identifier.
          Identifier
        - Definition: Identifies a user-defined profile of the customization
          of UBL being used.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Profile Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BasicProcurementProcess
    profile_execution_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Profile Execution
          Identifier. Identifier
        - Definition: Identifies an instance of executing a profile, to
          associate all transactions in a collaboration.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Profile Execution Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
        - Examples: BPP-1001
    id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Identifier
        - Definition: An identifier for this document, assigned by the
          sender.
        - Cardinality: 1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    carrier_assigned_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Carrier Assigned_
          Identifier. Identifier
        - Definition: Reference number assigned by a carrier or its agent to
          identify a specific shipment, such as a booking reference number
          when cargo space is reserved prior to loading.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Carrier Assigned
        - PropertyTerm: Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    uuid
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. UUID. Identifier
        - Definition: A universally unique identifier for an instance of
          this document.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: UUID
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    issue_date
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Issue Date. Date
        - Definition: The date, assigned by the sender, on which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Issue Date
        - RepresentationTerm: Date
        - DataType: Date. Type
    issue_time
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Issue Time. Time
        - Definition: The time, assigned by the sender, at which this
          document was issued.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Issue Time
        - RepresentationTerm: Time
        - DataType: Time. Type
    name
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Name
        - Definition: Text, assigned by the sender, that identifies this
          document to business users.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Name
        - RepresentationTerm: Name
        - DataType: Name. Type
    description
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Description. Text
        - Definition: Textual description of the document instance.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Description
        - RepresentationTerm: Text
        - DataType: Text. Type
    note
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Note. Text
        - Definition: Free-form text pertinent to this document, conveying
          information that is not contained explicitly in other structures.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Note
        - RepresentationTerm: Text
        - DataType: Text. Type
    document_status_code
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Document Status
          Code. Code
        - Definition: A code signifying the status of the Forwarding
          Instructions with respect to its original state. This code may be
          used if the document precedes the event and is subsequently found
          to be incorrect and in need of cancellation or revision.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Document Status Code
        - RepresentationTerm: Code
        - DataTypeQualifier: Document Status
        - DataType: Document Status_ Code. Type
    shipping_order_id
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Shipping Order
          Identifier. Identifier
        - Definition: Reference number to identify a Shipping Order.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Shipping Order Identifier
        - RepresentationTerm: Identifier
        - DataType: Identifier. Type
    to_order_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. To Order_ Indicator.
          Indicator
        - Definition: Indicates whether the transport document is consigned
          to order.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: To Order
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    ad_valorem_indicator
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Ad Valorem_
          Indicator. Indicator
        - Definition: A term used in commerce in reference to certain
          duties, called ad valorem duties, which are levied on commodities
          at certain rates per centum on their value.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Ad Valorem
        - PropertyTerm: Indicator
        - RepresentationTerm: Indicator
        - DataType: Indicator. Type
    declared_carriage_value_amount
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Declared Carriage_
          Value. Amount
        - Definition: Value declared by the shipper or his agent solely for
          the purpose of varying the carrier's level of liability from that
          provided in the contract of carriage in case of loss or damage to
          goods or delayed delivery.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Declared Carriage
        - PropertyTerm: Value
        - RepresentationTerm: Amount
        - DataType: Amount. Type
    other_instruction
        - ComponentType: BBIE
        - DictionaryEntryName: Forwarding Instructions. Other_ Instruction.
          Text
        - Definition: Contains other free-text instructions to the
          forwarders or carriers related to the shipment. This ought to be
          used only where such information cannot be represented in other
          structured information entities within the document.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Other
        - PropertyTerm: Instruction
        - RepresentationTerm: Text
        - DataType: Text. Type
    consignor_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Consignor_ Party.
          Party
        - Definition: The Party who is reponsible for sending the goods.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Consignor
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consignor (WCO ID 71 and 72)
    carrier_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Carrier_ Party.
          Party
        - Definition: The Party who provides the transport of goods between
          named points.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Carrier
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Transport Company, Shipping Line, NVOCC,
          Airline, Haulier, Courier, Carrier (WCO ID 49 and 50)
    freight_forwarder_party
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Freight Forwarder_
          Party. Party
        - Definition: The Party who combines individual smaller consignments
          into a single larger shipment (a so-called consolidated
          consignment or shipment) which is sent to a counterpart who
          mirrors the consolidator's activity by dividing the consolidated
          consignment into its original components.
        - Cardinality: 0..1
        - ObjectClass: Forwarding Instructions
        - PropertyTermQualifier: Freight Forwarder
        - PropertyTerm: Party
        - AssociatedObjectClass: Party
        - RepresentationTerm: Party
        - AlternativeBusinessTerms: Consolidator (WCO ID 192 AND 193)
    shipment
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Shipment
        - Definition: An identifiable collection of one or more goods items
          to be transported between the seller party and the buyer party.
        - Cardinality: 1
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Shipment
        - AssociatedObjectClass: Shipment
        - RepresentationTerm: Shipment
    document_reference
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Document Reference
        - Definition: A reference to another document associated with this
          document.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Document Reference
        - AssociatedObjectClass: Document Reference
        - RepresentationTerm: Document Reference
    exchange_rate
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Exchange Rate
        - Definition: Information about the rate of exchange (conversion)
          between two currencies.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Exchange Rate
        - AssociatedObjectClass: Exchange Rate
        - RepresentationTerm: Exchange Rate
    document_distribution
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Document
          Distribution
        - Definition: A list of interested parties to whom this document is
          distributed.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
        - PropertyTerm: Document Distribution
        - AssociatedObjectClass: Document Distribution
        - RepresentationTerm: Document Distribution
    signature
        - ComponentType: ASBIE
        - DictionaryEntryName: Forwarding Instructions. Signature
        - Definition: A signature applied to this document.
        - Cardinality: 0..n
        - ObjectClass: Forwarding Instructions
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
class ForwardingInstructions(ForwardingInstructionsType):
    """
    A document issued to a forwarder, giving instructions regarding the
    action to be taken for the forwarding of goods described therein.

    Forwarding Instructions is used by any party who gives instructions for
    the transportation services required for a consignment of goods to any
    party who is contracted to provide the transportation services. The
    parties who issue this document are commonly referred to as the shipper
    or consignor, while the parties who receive this document are
    forwarders, carriers, shipping agents, etc. This document may also be
    issued by a forwarder or shipping agent in its capacity as a shipper.
    This document can be used to arrange for the transportation (1) of
    different types of goods or cargoes; (2) whether containerized or
    non-containerized; (3) through different modes of transport including
    multi-modal; and (4) from any origin to any destination.
    """

    class Meta:
        namespace = "urn:oasis:names:specification:ubl:schema:xsd:ForwardingInstructions-2"
