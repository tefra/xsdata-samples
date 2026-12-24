from __future__ import annotations

from dataclasses import dataclass, field

from .blacklists_in_frame_rel_structure import BlacklistsInFrameRelStructure
from .common_version_frame_structure import CommonVersionFrameStructure
from .customer_accounts_in_frame_rel_structure import (
    CustomerAccountsInFrameRelStructure,
)
from .customer_purchase_packages_in_frame_rel_structure import (
    CustomerPurchasePackagesInFrameRelStructure,
)
from .customers_in_frame_rel_structure import CustomersInFrameRelStructure
from .fare_contracts_in_frame_rel_structure import (
    FareContractsInFrameRelStructure,
)
from .medium_access_devices_in_frame_rel_structure import (
    MediumAccessDevicesInFrameRelStructure,
)
from .retail_consortiums_in_frame_rel_structure import (
    RetailConsortiumsInFrameRelStructure,
)
from .retail_devices_in_frame_rel_structure import (
    RetailDevicesInFrameRelStructure,
)
from .sales_transactions_in_frame_rel_structure import (
    SalesTransactionsInFrameRelStructure,
)
from .travel_documents_in_frame_rel_structure import (
    TravelDocumentsInFrameRelStructure,
)
from .travel_specifications_in_frame_rel_structure import (
    TravelSpecificationsInFrameRelStructure,
)
from .types_of_retail_device_rel_structure import (
    TypesOfRetailDeviceRelStructure,
)
from .types_of_travel_document_in_frame_rel_structure import (
    TypesOfTravelDocumentInFrameRelStructure,
)
from .vehicle_journey_spot_allocations_rel_structure import (
    VehicleJourneySpotAllocationsRelStructure,
)
from .whitelists_in_frame_rel_structure import WhitelistsInFrameRelStructure

__NAMESPACE__ = "http://www.netex.org.uk/netex"


@dataclass(kw_only=True)
class SalesTransactionFrameVersionFrameStructure(CommonVersionFrameStructure):
    class Meta:
        name = "SalesTransactionFrame_VersionFrameStructure"

    types_of_retail_device: TypesOfRetailDeviceRelStructure | None = field(
        default=None,
        metadata={
            "name": "typesOfRetailDevice",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    retail_consortiums: RetailConsortiumsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "retailConsortiums",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    retail_devices: RetailDevicesInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "retailDevices",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customers: CustomersInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_accounts: CustomerAccountsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "customerAccounts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    fare_contracts: FareContractsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "fareContracts",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    medium_access_devices: MediumAccessDevicesInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "mediumAccessDevices",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    blacklists: BlacklistsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    whitelists: WhitelistsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_specifications: TravelSpecificationsInFrameRelStructure | None = (
        field(
            default=None,
            metadata={
                "name": "travelSpecifications",
                "type": "Element",
                "namespace": "http://www.netex.org.uk/netex",
            },
        )
    )
    sales_transactions: SalesTransactionsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "salesTransactions",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    types_of_travel_documents: (
        TypesOfTravelDocumentInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "typesOfTravelDocuments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    travel_documents: TravelDocumentsInFrameRelStructure | None = field(
        default=None,
        metadata={
            "name": "travelDocuments",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    customer_purchase_packages: (
        CustomerPurchasePackagesInFrameRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "customerPurchasePackages",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
    vehicle_journey_spot_allocations: (
        VehicleJourneySpotAllocationsRelStructure | None
    ) = field(
        default=None,
        metadata={
            "name": "vehicleJourneySpotAllocations",
            "type": "Element",
            "namespace": "http://www.netex.org.uk/netex",
        },
    )
