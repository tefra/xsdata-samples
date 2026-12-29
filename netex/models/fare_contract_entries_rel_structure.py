from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass, field
from decimal import Decimal
from typing import Any, ForwardRef

from .containment_aggregation_structure import ContainmentAggregationStructure
from .customer_account_ref import CustomerAccountRef
from .customer_purchase_package_elements_rel_structure import (
    CustomerPurchasePackageElementsRelStructure,
)
from .customer_purchase_package_prices_rel_structure import (
    CustomerPurchasePackagePricesRelStructure,
)
from .customer_purchase_package_ref import CustomerPurchasePackageRef
from .customer_purchase_package_status_enumeration import (
    CustomerPurchasePackageStatusEnumeration,
)
from .customer_purchase_parameter_assignments_rel_structure import (
    CustomerPurchaseParameterAssignmentsRelStructure,
)
from .customer_ref import CustomerRef
from .distribution_assignments_rel_structure import (
    DistributionAssignmentsRelStructure,
)
from .emv_card_ref import EmvCardRef
from .fare_contract_entry_ref import FareContractEntryRef
from .fare_contract_entry_version_structure import (
    FareContractEntryVersionStructure,
)
from .fare_contract_ref import FareContractRef
from .medium_application_instance_ref import MediumApplicationInstanceRef
from .mobile_device_ref import MobileDeviceRef
from .multilingual_string import MultilingualString
from .offered_travel_specification import OfferedTravelSpecification
from .offered_travel_specification_ref import OfferedTravelSpecificationRef
from .one_to_many_relationship_structure import OneToManyRelationshipStructure
from .organisational_unit_ref import OrganisationalUnitRef
from .payment_method_enumeration import PaymentMethodEnumeration
from .point_version_structure import PointVersionStructure
from .price_rule_step_results_rel_structure import (
    PriceRuleStepResultsRelStructure,
)
from .price_unit_ref import PriceUnitRef
from .priceable_object_version_structure import PriceableObjectVersionStructure
from .private_code import PrivateCode
from .private_code_structure import PrivateCodeStructure
from .requested_travel_specification import RequestedTravelSpecification
from .requested_travel_specification_ref import RequestedTravelSpecificationRef
from .retail_device_ref import RetailDeviceRef
from .sales_offer_package_ref import SalesOfferPackageRef
from .sales_transaction_ref import SalesTransactionRef
from .sales_transaction_refs_rel_structure import (
    SalesTransactionRefsRelStructure,
)
from .smartcard_ref import SmartcardRef
from .travel_documents_rel_structure import TravelDocumentsRelStructure
from .travel_specification import TravelSpecification
from .travel_specification_ref import TravelSpecificationRef
from .travel_specification_summary_view import TravelSpecificationSummaryView
from .travel_specifications_rel_structure import (
    TravelSpecificationsRelStructure,
)
from .type_of_payment_method_ref import TypeOfPaymentMethodRef

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class FareContractEntriesRelStructure(ContainmentAggregationStructure):
    """
    Type for a list of FARE CONTRACT ENTRYs.
    """

    class Meta:
        name = "fareContractEntries_RelStructure"

    choice: Sequence[
        SalesTransactionRef
        | OfferedTravelSpecificationRef
        | RequestedTravelSpecificationRef
        | TravelSpecificationRef
        | FareContractEntryRef
        | SalesTransaction
        | OfferedTravelSpecification
        | RequestedTravelSpecification
        | TravelSpecification
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "SalesTransactionRef",
                    "type": SalesTransactionRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OfferedTravelSpecificationRef",
                    "type": OfferedTravelSpecificationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RequestedTravelSpecificationRef",
                    "type": RequestedTravelSpecificationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TravelSpecificationRef",
                    "type": TravelSpecificationRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "FareContractEntryRef",
                    "type": FareContractEntryRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SalesTransaction",
                    "type": ForwardRef("SalesTransaction"),
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "OfferedTravelSpecification",
                    "type": OfferedTravelSpecification,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "RequestedTravelSpecification",
                    "type": RequestedTravelSpecification,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "TravelSpecification",
                    "type": TravelSpecification,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class CustomerPurchasePackageVersionStructure(PriceableObjectVersionStructure):
    """
    Type for CUSTOMER PURCHASE PACKAGE.

    Attributes:
        private_code: DEPRECATED - use privateCodes. -v2.0
        sales_offer_package_ref:
        customer_ref:
        customer_account_ref:
        fare_contract_ref:
        customer_purchase_package_status: Status of CUSTOMER PURCHASE
            PACKAGE +v1.1
        travel_specification_summary_view:
        travel_specifications: TRAVEL SPECIFICATIONs for FARE CONTRACT.
        validity_parameter_assignments: PARAMETER ASSIGNMENTs applying
            to whole CUSTOMER PURCHASE PACKAGE.
        distribution_assignments: DiISTRIBUTION ASSIGNMENTS for CUSTOMER
            PURCHASE PACKAGE.
        customer_purchase_package_elements: CUSTOMER PURCHASE PACKAGE
            ELEMENTs in CUSTOMER PURCHASE PACKAGE.
        sales_transaction_ref:
        sales_transactions: SALES TRANSACTIONs for CUSTOMER PURCHASE
            PACKAGE.
        prices: PRICEs of CUSTOMER PURCHASE PACKAGE ELEMENT.
        travel_documents: TRAVEL DOCUMENTs associated with package
        medium_access_device_ref:
        medium_application_instance_ref:
        customer_purchase_package_entries: FARE CONTRACT ENTRIES
            relating to CUSTOMER PURCHASE PACKAGE. May be references to
            ENTRIEs held, or entry instances inlined here for
            convenience so that , they may exchanged along with package.
            This can include any type of entry: note that TRAVEL
            SPECIFICATIONs and SALES TRANSACTIONS may be referenced
            separately by a given PACKAGE. +v2.0
    """

    class Meta:
        name = "CustomerPurchasePackage_VersionStructure"

    private_code: PrivateCode | None = field(
        default=None,
        metadata={
            "name": "PrivateCode",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sales_offer_package_ref: SalesOfferPackageRef | None = field(
        default=None,
        metadata={
            "name": "SalesOfferPackageRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_ref: CustomerRef | None = field(
        default=None,
        metadata={
            "name": "CustomerRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_account_ref: CustomerAccountRef | None = field(
        default=None,
        metadata={
            "name": "CustomerAccountRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_contract_ref: FareContractRef | None = field(
        default=None,
        metadata={
            "name": "FareContractRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_purchase_package_status: (
        CustomerPurchasePackageStatusEnumeration | None
    ) = field(
        default=None,
        metadata={
            "name": "CustomerPurchasePackageStatus",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_specification_summary_view: (
        TravelSpecificationSummaryView | None
    ) = field(
        default=None,
        metadata={
            "name": "TravelSpecificationSummaryView",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_specifications: TravelSpecificationsRelStructure | None = field(
        default=None,
        metadata={
            "name": "travelSpecifications",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    validity_parameter_assignments: (
        CustomerPurchaseParameterAssignmentsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "validityParameterAssignments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    distribution_assignments: DistributionAssignmentsRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "distributionAssignments",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    customer_purchase_package_elements: (
        CustomerPurchasePackageElementsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "customerPurchasePackageElements",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sales_transaction_ref: SalesTransactionRef | None = field(
        default=None,
        metadata={
            "name": "SalesTransactionRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    sales_transactions: SalesTransactionRefsRelStructure | None = field(
        default=None,
        metadata={
            "name": "salesTransactions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    prices: CustomerPurchasePackagePricesRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_documents: TravelDocumentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "travelDocuments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    medium_access_device_ref: (
        MobileDeviceRef | EmvCardRef | SmartcardRef | None
    ) = field(
        default=None,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "MobileDeviceRef",
                    "type": MobileDeviceRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "EmvCardRef",
                    "type": EmvCardRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "SmartcardRef",
                    "type": SmartcardRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
        },
    )
    medium_application_instance_ref: MediumApplicationInstanceRef | None = (
        field(
            default=None,
            metadata={
                "name": "MediumApplicationInstanceRef",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    customer_purchase_package_entries: (
        FareContractEntriesRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "customerPurchasePackageEntries",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class CustomerPurchasePackage(CustomerPurchasePackageVersionStructure):
    """
    A purchase of a SALES OFFER PACKAGE by a CUSTOMER, giving access rights
    to one or several FARE PRODUCTs materialised as one or several TRAVEL
    DOCUMENTs.
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )


@dataclass(kw_only=True)
class CustomerPurchasePackagesRelStructure(OneToManyRelationshipStructure):
    """
    Type for containment in frame of CUSTOMER PURCHASE PACKAGE.
    """

    class Meta:
        name = "customerPurchasePackages_RelStructure"

    customer_purchase_package_or_customer_purchase_package_ref: Sequence[
        CustomerPurchasePackage | CustomerPurchasePackageRef
    ] = field(
        default_factory=list,
        metadata={
            "type": "Elements",
            "choices": (
                {
                    "name": "CustomerPurchasePackage",
                    "type": CustomerPurchasePackage,
                    "namespace": "http://www.netex.org.uk/netex",
                },
                {
                    "name": "CustomerPurchasePackageRef",
                    "type": CustomerPurchasePackageRef,
                    "namespace": "http://www.netex.org.uk/netex",
                },
            ),
            "min_occurs": 1,
        },
    )


@dataclass(kw_only=True)
class SalesTransactionVersionStructure(FareContractEntryVersionStructure):
    """
    Type for SALES TRANSACTION.

    Attributes:
        amount: PRICE amount. in specified currency.
        currency: Currency of Price ISO 4217.
        price_unit_ref:
        units: Other units for PRICE (If not in a currency).
        rule_step_results: Interim amounts for any pricing rules applied
            to derive price , for example VAT amount charged. +v1.1
        payment_method: Method of payment used.
        type_of_payment_method_ref:
        card_number: Card number used,
        travel_specifications: Travel details bought by Sales
            Transaction such as validity, price, origin and destination.
        customer_purchase_packages: Customer Purchase Packages bought by
            Sales Transaction
        travel_documents: TRAVEL DOCUMENTS materialising SALES
            TRANSACTION.
        collection_point_ref: Point at which to be collected.
        collection_note: Note on how to collect.
        organisational_unit_ref:
        retail_device_ref:
    """

    class Meta:
        name = "SalesTransaction_VersionStructure"

    amount: Decimal | None = field(
        default=None,
        metadata={
            "name": "Amount",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    currency: str | None = field(
        default=None,
        metadata={
            "name": "Currency",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
            "min_length": 3,
            "max_length": 3,
            "pattern": r"^(?:[A-Z][A-Z][A-Z])$",
        },
    )
    price_unit_ref: PriceUnitRef | None = field(
        default=None,
        metadata={
            "name": "PriceUnitRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    units: Decimal | None = field(
        default=None,
        metadata={
            "name": "Units",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    rule_step_results: PriceRuleStepResultsRelStructure | None = field(
        default=None,
        metadata={
            "name": "ruleStepResults",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    payment_method: PaymentMethodEnumeration | None = field(
        default=None,
        metadata={
            "name": "PaymentMethod",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    type_of_payment_method_ref: TypeOfPaymentMethodRef | None = field(
        default=None,
        metadata={
            "name": "TypeOfPaymentMethodRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    card_number: PrivateCodeStructure | None = field(
        default=None,
        metadata={
            "name": "CardNumber",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_specifications: TravelSpecificationsRelStructure | None = field(
        default=None,
        metadata={
            "name": "travelSpecifications",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_purchase_packages: CustomerPurchasePackagesRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "customerPurchasePackages",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    travel_documents: TravelDocumentsRelStructure | None = field(
        default=None,
        metadata={
            "name": "travelDocuments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    collection_point_ref: PointVersionStructure | None = field(
        default=None,
        metadata={
            "name": "CollectionPointRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    collection_note: MultilingualString | None = field(
        default=None,
        metadata={
            "name": "CollectionNote",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    organisational_unit_ref: OrganisationalUnitRef | None = field(
        default=None,
        metadata={
            "name": "OrganisationalUnitRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    retail_device_ref: RetailDeviceRef | None = field(
        default=None,
        metadata={
            "name": "RetailDeviceRef",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )


@dataclass(kw_only=True)
class SalesTransaction(SalesTransactionVersionStructure):
    """
    A SALE OF a FIXED PACKAGE or a SALE OF a RELOADABLE PACKAGE.

    Attributes:
        validity_conditions_or_valid_between:
        alternative_texts: Additional Translations of text elements.
        id:
    """

    class Meta:
        namespace = "http://www.netex.org.uk/netex"

    validity_conditions_or_valid_between: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    alternative_texts: Any = field(
        init=False,
        default=None,
        metadata={
            "type": "Ignore",
        },
    )
    id: str = field(
        metadata={
            "type": "Attribute",
        }
    )
