from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import AgentParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ContainingPackage
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Delivery
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import Despatch
from ubl.models.common.ubl_common_aggregate_components_2_5 import DespatchAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import FreightForwarderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import ImportCustomsExitOfficeLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import MaritimeTransport
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PhysicalLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import Pickup
from ubl.models.common.ubl_common_aggregate_components_2_5 import PickupLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import PreviousCustomsDeclaration
from ubl.models.common.ubl_common_aggregate_components_2_5 import RoadTransport
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ShipmentStage
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransitCustomsExitOfficeLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransitExporterParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportHandlingUnit
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportMeans
from ubl.models.common.ubl_common_aggregate_components_2_5 import ValidityPeriod
from ubl.models.common.ubl_common_basic_components_2_5 import ActualDespatchDate
from ubl.models.common.ubl_common_basic_components_2_5 import ActualDespatchTime
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import ContainerizedIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import GrossWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import JourneyId
from ubl.models.common.ubl_common_basic_components_2_5 import LicensePlateId
from ubl.models.common.ubl_common_basic_components_2_5 import LocationTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NatureOfTransactionCode
from ubl.models.common.ubl_common_basic_components_2_5 import PackagingTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationNationalityId
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceNumberId
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TotalGoodsItemQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TotalPackagesQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TransportModeCode
from ubl.models.common.ubl_common_basic_components_2_5 import VesselId
from ubl.models.common.ubl_common_extension_components_2_5 import ExtensionContent
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextension
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextensions
from ubl.models.maindoc.ubl_transit_customs_declaration_2_5 import TransitCustomsDeclaration
from xsdata.formats.dataclass.models.generics import AnyElement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = TransitCustomsDeclaration(
    id=Id(
        value='2345678-910'
    ),
    issue_date=IssueDate(
        value=XmlDate(2013, 9, 15)
    ),
    issue_time=IssueTime(
        value=XmlTime(15, 31, 0, 0, 0)
    ),
    nature_of_transaction_code=NatureOfTransactionCode(
        value='T1'
    ),
    validity_period=ValidityPeriod(
        end_date=EndDate(
            value=XmlDate(1967, 8, 13)
        )
    ),
    transit_customs_exit_office_location=TransitCustomsExitOfficeLocation(
        id=Id(
            value='FI001800'
        )
    ),
    import_customs_exit_office_location=ImportCustomsExitOfficeLocation(
        id=Id(
            value='CH002621'
        )
    ),
    transit_exporter_party=TransitExporterParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='1234567-8'
                )
            ),
        ),
        physical_location=PhysicalLocation(
            address=Address(
                city_name=(
                    CityName(
                        value='Espoo'
                    ),
                )
            )
        )
    ),
    consignor_party=ConsignorParty(
        party_name=(
            PartyName(
                name=Name(
                    value='AOO Tehnika'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Komsomolskaja pl., 158'
                ),
            ),
            city_name=(
                CityName(
                    value='Moskva'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='107842'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='RU'
                )
            )
        ),
        agent_party=AgentParty(
            party_name=(
                PartyName(
                    name=Name(
                        value='Ylermi Huisi 09-55555555'
                    )
                ),
            )
        )
    ),
    consignee_party=ConsigneeParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Automat AG'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Stahlstrass 5'
                ),
            ),
            city_name=(
                CityName(
                    value='Bern'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='CH-3007'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='CH'
                )
            )
        )
    ),
    freight_forwarder_party=FreightForwarderParty(
        party_identification=(
            PartyIdentification(
                ublextensions=Ublextensions(
                    ublextension=(
                        Ublextension(
                            extension_content=ExtensionContent(
                                other_element=AnyElement(
                                    qname='{http://tulli.fi/schema/external/ncts/dme/v1}IDExtension',
                                    text='T0002'
                                )
                            )
                        ),
                    )
                ),
                id=Id(
                    value='FI1234567-8'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Huisin Huolinta Oy'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Tiilitie 5'
                ),
            ),
            city_name=(
                CityName(
                    value='Espoo'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='02340'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='FI'
                )
            )
        )
    ),
    customs_party=CustomsParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='0245442-8'
                )
            ),
        )
    ),
    shipment=(
        Shipment(
            id=Id(
                value='S1'
            ),
            gross_weight_measure=GrossWeightMeasure(
                value=Decimal(30),
                unit_code='KGM'
            ),
            consignment=(
                Consignment(
                    id=Id(
                        value='C1'
                    ),
                    containerized_indicator=ContainerizedIndicator(
                        value=True
                    ),
                    total_goods_item_quantity=TotalGoodsItemQuantity(
                        value=Decimal(1)
                    ),
                    total_packages_quantity=TotalPackagesQuantity(
                        value=Decimal(5)
                    ),
                    transport_handling_unit=(
                        TransportHandlingUnit(
                            id=Id(
                                value='ABCD123456-7'
                            )
                        ),
                    )
                ),
            ),
            goods_item=(
                GoodsItem(
                    sequence_number_id=SequenceNumberId(
                        value='1'
                    ),
                    description=(
                        Description(
                            value='kattovalaisimia lasia'
                        ),
                    ),
                    gross_weight_measure=GrossWeightMeasure(
                        value=Decimal(30),
                        unit_code='KGM'
                    ),
                    pickup=Pickup(
                        pickup_location=PickupLocation(
                            id=Id(
                                value='FI1234567-8R0001'
                            ),
                            location_type_code=LocationTypeCode(
                                value='L'
                            )
                        )
                    ),
                    containing_package=(
                        ContainingPackage(
                            id=Id(
                                value='567-3456'
                            ),
                            quantity=Quantity(
                                value=Decimal(5)
                            ),
                            packaging_type_code=PackagingTypeCode(
                                value='CS'
                            )
                        ),
                    )
                ),
            ),
            shipment_stage=(
                ShipmentStage(
                    transport_mode_code=TransportModeCode(
                        value='3'
                    ),
                    transport_means=TransportMeans(
                        registration_nationality_id=RegistrationNationalityId(
                            value='FI'
                        ),
                        road_transport=RoadTransport(
                            license_plate_id=LicensePlateId(
                                value='PBB-123'
                            )
                        )
                    )
                ),
                ShipmentStage(
                    transport_mode_code=TransportModeCode(
                        value='1'
                    ),
                    transport_means=TransportMeans(
                        journey_id=JourneyId(
                            value='TM1'
                        ),
                        registration_nationality_id=RegistrationNationalityId(
                            value='EE'
                        ),
                        maritime_transport=MaritimeTransport(
                            vessel_id=VesselId(
                                value='Eestiship'
                            )
                        )
                    )
                ),
            ),
            delivery=Delivery(
                delivery_address=DeliveryAddress(
                    country=Country(
                        identification_code=IdentificationCode(
                            value='CH'
                        )
                    )
                ),
                despatch=Despatch(
                    actual_despatch_date=ActualDespatchDate(
                        value=XmlDate(2013, 9, 15)
                    ),
                    actual_despatch_time=ActualDespatchTime(
                        value=XmlTime(16, 0, 0, 0, 0)
                    ),
                    despatch_address=DespatchAddress(
                        country=Country(
                            identification_code=IdentificationCode(
                                value='RU'
                            )
                        )
                    )
                )
            )
        ),
    ),
    previous_customs_declaration=(
        PreviousCustomsDeclaration(
            id=Id(
                value='HUISI000000002'
            )
        ),
    )
)
