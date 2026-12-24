from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AdditionalItemProperty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import Attestation
from ubl.models.common.ubl_common_aggregate_components_2_5 import AttestationLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import CommodityClassification
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryTerms
from ubl.models.common.ubl_common_aggregate_components_2_5 import Despatch
from ubl.models.common.ubl_common_aggregate_components_2_5 import Dimension
from ubl.models.common.ubl_common_aggregate_components_2_5 import FreightAllowanceCharge
from ubl.models.common.ubl_common_aggregate_components_2_5 import FreightForwarderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import IssuerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import ItemInstance
from ubl.models.common.ubl_common_aggregate_components_2_5 import LoadingPortLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import Location
from ubl.models.common.ubl_common_aggregate_components_2_5 import LotIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import MainCarriageShipmentStage
from ubl.models.common.ubl_common_aggregate_components_2_5 import ManufacturerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import MaximumTemperature
from ubl.models.common.ubl_common_aggregate_components_2_5 import MeasurementDimension
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginalDepartureCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import Package
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import Period
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestedDeliveryTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestedPickupTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEquipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEquipmentSeal
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportHandlingUnit
from ubl.models.common.ubl_common_aggregate_components_2_5 import UnloadingPortLocation
from ubl.models.common.ubl_common_basic_components_2_5 import AcceptanceIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import AdditionalStreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Amount
from ubl.models.common.ubl_common_basic_components_2_5 import AttributeId
from ubl.models.common.ubl_common_basic_components_2_5 import BestBeforeDate
from ubl.models.common.ubl_common_basic_components_2_5 import ChargeIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CommodityCode
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import DeliveryInstructions
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import GrossWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IndustryClassificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import LotNumberId
from ubl.models.common.ubl_common_basic_components_2_5 import ManufactureDate
from ubl.models.common.ubl_common_basic_components_2_5 import Measure
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NetWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import PackQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import PackagingTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceId
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TotalPackageQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TransportModeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.common.ubl_common_basic_components_2_5 import Value
from ubl.models.common.ubl_common_basic_components_2_5 import ValueQuantity
from ubl.models.maindoc.ubl_goods_certificate_2_5 import GoodsCertificate
from xsdata.models.datatype import XmlDate


obj = GoodsCertificate(
    id=Id(
        value='ExampleID'
    ),
    uuid=Uuid(
        value='ExampleUUID'
    ),
    issue_date=IssueDate(
        value=XmlDate(2020, 6, 23)
    ),
    type_code=TypeCode(
        value='ChinaFish'
    ),
    consignor_party=ConsignorParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='1234'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='ConsignorExample'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='ExampleStreet'
                ),
            ),
            city_name=(
                CityName(
                    value='Example City'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='1234'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                ),
                name=Name(
                    value='Denmark'
                )
            )
        ),
        party_legal_entity=(
            PartyLegalEntity(
                company_id=CompanyId(
                    value='DK12345678'
                )
            ),
        ),
        contact=Contact(
            id=Id(
                value='8447'
            ),
            name=Name(
                value='Document Robot'
            )
        )
    ),
    freight_forwarder_party=FreightForwarderParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='13234212'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Example Shipping'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Street'
                ),
            ),
            city_name=(
                CityName(
                    value='City'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='Post'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                )
            )
        ),
        party_legal_entity=(
            PartyLegalEntity(
                company_id=CompanyId(
                    value='1323421212'
                )
            ),
        ),
        contact=Contact(
            id=Id(
                value='11'
            )
        )
    ),
    issuer_party=IssuerParty(
        party_name=(
            PartyName(
                name=Name(
                    value='ConsignorExample'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='ExampleStreet'
                ),
            ),
            city_name=(
                CityName(
                    value='Example City'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='1234'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DK'
                ),
                name=Name(
                    value='Denmark'
                )
            )
        ),
        party_legal_entity=(
            PartyLegalEntity(
                company_id=CompanyId(
                    value='DK12345678'
                )
            ),
        ),
        contact=Contact(
            id=Id(
                value='8447'
            ),
            name=Name(
                value='Document Robot'
            )
        )
    ),
    shipment=Shipment(
        id=Id(
            value='381944545'
        ),
        consignment=(
            Consignment(
                id=Id(
                    value='2076084807'
                ),
                gross_weight_measure=GrossWeightMeasure(
                    value=Decimal('774.14400'),
                    unit_code='KG'
                ),
                net_weight_measure=NetWeightMeasure(
                    value=Decimal('604.80000'),
                    unit_code='KG'
                ),
                sequence_id=SequenceId(
                    value='203'
                ),
                delivery_instructions=(
                    DeliveryInstructions(
                        value='El Dorado'
                    ),
                ),
                requested_pickup_transport_event=RequestedPickupTransportEvent(
                    contact=(
                        Contact(
                            name=Name(
                                value='ExampleName'
                            )
                        ),
                    ),
                    location=Location(
                        id=Id(
                            value='M165',
                            scheme_id='AuthorisationNumber'
                        ),
                        address=Address(
                            street_name=(
                                StreetName(
                                    value='ExampleStreet 1'
                                ),
                            ),
                            city_name=(
                                CityName(
                                    value='Videbæk'
                                ),
                            ),
                            postal_zone=(
                                PostalZone(
                                    value='6920'
                                ),
                            ),
                            address_line=(
                                AddressLine(
                                    line=(
                                        Line(
                                            value='ExampleStreet 1, DK-6920 Videbæk'
                                        ),
                                    )
                                ),
                            ),
                            country=Country(
                                identification_code=IdentificationCode(
                                    value='DK'
                                ),
                                name=Name(
                                    value='Denmark'
                                )
                            )
                        )
                    ),
                    period=(
                        Period(
                            start_date=StartDate(
                                value=XmlDate(2020, 6, 2)
                            ),
                            end_date=EndDate(
                                value=XmlDate(2020, 6, 2)
                            )
                        ),
                    )
                ),
                requested_delivery_transport_event=RequestedDeliveryTransportEvent(
                    location=Location(
                        address=Address(
                            street_name=(
                                StreetName(
                                    value='StreetName Example'
                                ),
                            ),
                            city_name=(
                                CityName(
                                    value='El Dorado'
                                ),
                            ),
                            country=Country(
                                identification_code=IdentificationCode(
                                    value='PA'
                                ),
                                name=Name(
                                    value='Panama'
                                )
                            )
                        )
                    ),
                    period=(
                        Period(
                            start_date=StartDate(
                                value=XmlDate(2020, 7, 1)
                            ),
                            end_date=EndDate(
                                value=XmlDate(2020, 7, 1)
                            )
                        ),
                    )
                ),
                consignee_party=ConsigneeParty(
                    party_identification=(
                        PartyIdentification(
                            id=Id(
                                value='0004424005'
                            )
                        ),
                    ),
                    party_name=(
                        PartyName(
                            name=Name(
                                value='ConsigneeExample'
                            )
                        ),
                    ),
                    postal_address=PostalAddress(
                        street_name=(
                            StreetName(
                                value='StreetName Example'
                            ),
                        ),
                        additional_street_name=(
                            AdditionalStreetName(
                                value='AdditionalStreet Example'
                            ),
                        ),
                        city_name=(
                            CityName(
                                value='El Dorado'
                            ),
                        ),
                        country=Country(
                            identification_code=IdentificationCode(
                                value='PA'
                            ),
                            name=Name(
                                value='Panama'
                            )
                        )
                    )
                ),
                consignor_party=ConsignorParty(
                    party_identification=(
                        PartyIdentification(
                            id=Id(
                                value='1080'
                            )
                        ),
                    ),
                    party_name=(
                        PartyName(
                            name=Name(
                                value='ExampleName'
                            )
                        ),
                    ),
                    postal_address=PostalAddress(
                        street_name=(
                            StreetName(
                                value='ExampleStreet'
                            ),
                        ),
                        city_name=(
                            CityName(
                                value='Viby J'
                            ),
                        ),
                        postal_zone=(
                            PostalZone(
                                value='8260'
                            ),
                        ),
                        country=Country(
                            identification_code=IdentificationCode(
                                value='DK'
                            ),
                            name=Name(
                                value='Denmark'
                            )
                        )
                    )
                ),
                original_departure_country=OriginalDepartureCountry(
                    identification_code=IdentificationCode(
                        value='DK'
                    ),
                    name=Name(
                        value='Denmark'
                    )
                ),
                delivery_terms=DeliveryTerms(
                    id=Id(
                        value='CIP'
                    ),
                    delivery_location=DeliveryLocation(
                        name=Name(
                            value='Balboa Port'
                        )
                    )
                ),
                freight_allowance_charge=(
                    FreightAllowanceCharge(
                        charge_indicator=ChargeIndicator(
                            value=True
                        ),
                        amount=Amount(
                            value=Decimal('0.00'),
                            currency_id='DKK'
                        )
                    ),
                ),
                main_carriage_shipment_stage=(
                    MainCarriageShipmentStage(
                        transport_mode_code=TransportModeCode(
                            value='1',
                            name='Sea'
                        ),
                        loading_port_location=LoadingPortLocation(
                            id=Id(
                                value='Aarhus'
                            )
                        ),
                        unloading_port_location=UnloadingPortLocation(
                            id=Id(
                                value='Balboa Port'
                            )
                        )
                    ),
                ),
                transport_handling_unit=(
                    TransportHandlingUnit(
                        id=Id(
                            value='USRM3656679'
                        ),
                        total_package_quantity=TotalPackageQuantity(
                            value=Decimal(1),
                            unit_code='EA'
                        ),
                        transport_equipment=(
                            TransportEquipment(
                                transport_equipment_seal=(
                                    TransportEquipmentSeal(
                                        id=Id(
                                            value='7654321'
                                        )
                                    ),
                                )
                            ),
                        ),
                        maximum_temperature=MaximumTemperature(
                            attribute_id=AttributeId(
                                value='TC'
                            ),
                            measure=Measure(
                                value=Decimal('3.00'),
                                unit_code='CEL'
                            ),
                            description=(
                                Description(
                                    value='Chilled'
                                ),
                            )
                        ),
                        package=(
                            Package(
                                id=Id(
                                    value='2076084807'
                                ),
                                quantity=Quantity(
                                    value=Decimal(1),
                                    unit_code='EA'
                                ),
                                packaging_type_code=PackagingTypeCode(
                                    value='CT'
                                ),
                                goods_item=(
                                    GoodsItem(
                                        id=Id(
                                            value='000010'
                                        ),
                                        gross_weight_measure=GrossWeightMeasure(
                                            value=Decimal('774.14400'),
                                            unit_code='KG'
                                        ),
                                        net_weight_measure=NetWeightMeasure(
                                            value=Decimal('604.80000'),
                                            unit_code='KG'
                                        ),
                                        quantity=Quantity(
                                            value=Decimal('63.000'),
                                            unit_code='CT'
                                        ),
                                        item=(
                                            Item(
                                                description=(
                                                    Description(
                                                        value='ItemExample'
                                                    ),
                                                ),
                                                pack_quantity=PackQuantity(
                                                    value=Decimal(63),
                                                    unit_code='EA'
                                                ),
                                                name=(
                                                    Name(
                                                        value='Dairy Products'
                                                    ),
                                                ),
                                                sellers_item_identification=SellersItemIdentification(
                                                    id=Id(
                                                        value='123456'
                                                    )
                                                ),
                                                origin_country=OriginCountry(
                                                    identification_code=IdentificationCode(
                                                        value='DK'
                                                    ),
                                                    name=Name(
                                                        value='Denmark'
                                                    )
                                                ),
                                                commodity_classification=(
                                                    CommodityClassification(
                                                        commodity_code=CommodityCode(
                                                            value='19011000'
                                                        )
                                                    ),
                                                ),
                                                additional_item_property=(
                                                    AdditionalItemProperty(
                                                        name=Name(
                                                            value='AnimalSpecies'
                                                        ),
                                                        value=Value(
                                                            value='Bovine'
                                                        )
                                                    ),
                                                ),
                                                manufacturer_party=(
                                                    ManufacturerParty(
                                                        industry_classification_code=(
                                                            IndustryClassificationCode(
                                                                value='Dairy'
                                                            ),
                                                        ),
                                                        party_identification=(
                                                            PartyIdentification(
                                                                id=Id(
                                                                    value='M165',
                                                                    scheme_id='AuthorisationNumber'
                                                                )
                                                            ),
                                                        ),
                                                        party_name=(
                                                            PartyName(
                                                                name=Name(
                                                                    value='ExampleName'
                                                                )
                                                            ),
                                                        ),
                                                        postal_address=PostalAddress(
                                                            street_name=(
                                                                StreetName(
                                                                    value='ExampleStreet 1'
                                                                ),
                                                            ),
                                                            city_name=(
                                                                CityName(
                                                                    value='Videbæk'
                                                                ),
                                                            ),
                                                            postal_zone=(
                                                                PostalZone(
                                                                    value='6920'
                                                                ),
                                                            ),
                                                            address_line=(
                                                                AddressLine(
                                                                    line=(
                                                                        Line(
                                                                            value='ExampleStreet 1, DK-6920 Videbæk'
                                                                        ),
                                                                    )
                                                                ),
                                                            ),
                                                            country=Country(
                                                                identification_code=IdentificationCode(
                                                                    value='DK'
                                                                ),
                                                                name=Name(
                                                                    value='Denmark'
                                                                )
                                                            )
                                                        )
                                                    ),
                                                ),
                                                item_instance=(
                                                    ItemInstance(
                                                        manufacture_date=ManufactureDate(
                                                            value=XmlDate(2019, 12, 8)
                                                        ),
                                                        best_before_date=BestBeforeDate(
                                                            value=XmlDate(2022, 12, 8)
                                                        ),
                                                        additional_item_property=(
                                                            AdditionalItemProperty(
                                                                name=Name(
                                                                    value='LineNetWeight'
                                                                ),
                                                                value_quantity=ValueQuantity(
                                                                    value=Decimal('604.8'),
                                                                    unit_code='KG'
                                                                )
                                                            ),
                                                            AdditionalItemProperty(
                                                                name=Name(
                                                                    value='LineGrossWeight'
                                                                ),
                                                                value_quantity=ValueQuantity(
                                                                    value=Decimal('774.144'),
                                                                    unit_code='KG'
                                                                )
                                                            ),
                                                            AdditionalItemProperty(
                                                                name=Name(
                                                                    value='Quantity'
                                                                ),
                                                                value_quantity=ValueQuantity(
                                                                    value=Decimal('63.000'),
                                                                    unit_code='CT'
                                                                )
                                                            ),
                                                        ),
                                                        lot_identification=LotIdentification(
                                                            lot_number_id=LotNumberId(
                                                                value='9390000757'
                                                            )
                                                        )
                                                    ),
                                                ),
                                                dimension=(
                                                    Dimension(
                                                        attribute_id=AttributeId(
                                                            value='NetWeight'
                                                        ),
                                                        measure=Measure(
                                                            value=Decimal('9.6'),
                                                            unit_code='KG'
                                                        )
                                                    ),
                                                    Dimension(
                                                        attribute_id=AttributeId(
                                                            value='LineNetWeight'
                                                        ),
                                                        measure=Measure(
                                                            value=Decimal('604.8'),
                                                            unit_code='KG'
                                                        )
                                                    ),
                                                    Dimension(
                                                        attribute_id=AttributeId(
                                                            value='GrossWeight'
                                                        ),
                                                        measure=Measure(
                                                            value=Decimal('12.288'),
                                                            unit_code='KG'
                                                        )
                                                    ),
                                                    Dimension(
                                                        attribute_id=AttributeId(
                                                            value='LineGrossWeight'
                                                        ),
                                                        measure=Measure(
                                                            value=Decimal('774.144'),
                                                            unit_code='KG'
                                                        )
                                                    ),
                                                )
                                            ),
                                        ),
                                        despatch=Despatch(
                                            id=Id(
                                                value='000010'
                                            )
                                        ),
                                        maximum_temperature=MaximumTemperature(
                                            attribute_id=AttributeId(
                                                value='TC'
                                            ),
                                            measure=Measure(
                                                value=Decimal('3.00'),
                                                unit_code='CEL'
                                            ),
                                            description=(
                                                Description(
                                                    value='Chilled'
                                                ),
                                            )
                                        )
                                    ),
                                ),
                                measurement_dimension=(
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='GrossWeight'
                                        ),
                                        measure=Measure(
                                            value=Decimal('774.14400'),
                                            unit_code='KG'
                                        )
                                    ),
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='NetWeight'
                                        ),
                                        measure=Measure(
                                            value=Decimal('604.80000'),
                                            unit_code='KG'
                                        )
                                    ),
                                )
                            ),
                        )
                    ),
                )
            ),
        )
    ),
    attestation=(
        Attestation(
            id=Id(
                value='1'
            ),
            acceptance_indicator=AcceptanceIndicator(
                value=True
            ),
            issuer_party=IssuerParty(
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='1'
                        )
                    ),
                )
            ),
            attestation_line=(
                AttestationLine(
                    description=(
                        Description(
                            value='\n\t\t\t\t\t\tfish or aquatic invertebrates caught in the country or region’s domestic sea or in the open sea or farming aquatic animals\n\t\t\t\t\t',
                            language_id='EN'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\tfisk eller havdyr, der ikke er pattedyr, som er fanget enten i landets eller regionens egne have eller i det åbne hav eller som stammer\n\t\t\t\t\t\tfra opdræt på åbent hav\n\t\t\t\t\t',
                            language_id='DK'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\t本国海域或公海捕捞的鱼类或水生无脊椎动物或养殖水生动物\n\t\t\t\t\t',
                            language_id='CN'
                        ),
                    )
                ),
            )
        ),
        Attestation(
            id=Id(
                value='2'
            ),
            acceptance_indicator=AcceptanceIndicator(
                value=False
            ),
            issuer_party=IssuerParty(
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='1'
                        )
                    ),
                )
            ),
            attestation_line=(
                AttestationLine(
                    description=(
                        Description(
                            value='\n\t\t\t\t\t\tfrom offal from plants, which are approved by the competent authority in Denmark for manufacture of aquatic products\n\t\t\t\t\t\tfor human consumption.\n\t\t\t\t\t',
                            language_id='EN'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\tfra afskær fra virksomheder, som er godkendt af den kompetente myndighed i Danmark til produktion\n\t\t\t\t\t\taf fiskeprodukter til human konsum\n\t\t\t\t\t',
                            language_id='DK'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\t经丹麦主管机构批准的供人类消费水产品加工厂的副产品\n\t\t\t\t\t',
                            language_id='CN'
                        ),
                    )
                ),
            )
        ),
        Attestation(
            id=Id(
                value='3'
            ),
            acceptance_indicator=AcceptanceIndicator(
                value=False
            ),
            issuer_party=IssuerParty(
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='1'
                        )
                    ),
                )
            ),
            attestation_line=(
                AttestationLine(
                    description=(
                        Description(
                            value='\n\t\t\t\t\t\tfish meal or fish oil from countries other than Denmark from establishments approved the AQSIQ. The fish meal or fish oil\n\t\t\t\t\t\tin question ____________________________________________(indicate name of product) is approved for export from said\n\t\t\t\t\t\tcountry to China and were only produced at ____________________________________________(indicate name and address\n\t\t\t\t\t\tof the producer as identified in the approval of AQSIQ) and were only exported to Denmark from \n\t\t\t\t\t\t____________________________________________ (indicate name and address of the producer/exporter as identified in the\n\t\t\t\t\t\timport permit)\n\t\t\t\t\t',
                            language_id='EN'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\tfiskemel eller fiskeolie fra andre lande, fra virksomheder, der er godkendt af AQSIQ. Det pågældende produkt\n\t\t\t\t\t\t(fiskemel eller fiskeolie)____________________________________________ (angiv produktets navn) er godkendt til eksport fra\n\t\t\t\t\t\tdet pågældende land til Kina og er udelukkende forarbejdet på ____________________________________________(angiv navn\n\t\t\t\t\t\tog adresse på producenten/eksportøren, således som denne er angivet i godkendelsen fra AQSIQ) og er udelukkende eksporteret til\n\t\t\t\t\t\tDanmark fra ____________________________________________ (angiv navn og adresse på eksportøren, således som denne er\n\t\t\t\t\t\tangivet i godkendelsen fra AQSIQ ) \n\t\t\t\t\t',
                            language_id='DK'
                        ),
                        Description(
                            value='\n\t\t\t\t\t\t经中国国家质量监督检验检疫总局批准的，丹麦以外其他国家的企业生产的鱼粉或鱼\n\t\t\t\t\t\t油。该鱼粉或鱼油____________________________________________（标明产品名称）已被准予从上述国家向中国出口\n\t\t\t\t\t\t且仅在____________________________________________（标明AQSIQ注册批准的生产商名称与地址）生产并仅从\n\t\t\t\t\t\t____________________________________________（标明进口许可中认定的生产商/出口商名称与地址）向丹麦出口。\n\t\t\t\t\t',
                            language_id='CN'
                        ),
                    )
                ),
            )
        ),
    )
)
