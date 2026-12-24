from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AdditionalDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import AgentParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import CommodityClassification
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsDeclaration
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsExitOfficeLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryTerms
from ubl.models.common.ubl_common_aggregate_components_2_5 import Despatch
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExporterParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import Location
from ubl.models.common.ubl_common_aggregate_components_2_5 import MainCarriageShipmentStage
from ubl.models.common.ubl_common_aggregate_components_2_5 import MeasurementDimension
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginalDepartureCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import Package
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import Period
from ubl.models.common.ubl_common_aggregate_components_2_5 import Pickup
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestedDeliveryTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestedPickupTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellersItemIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import SignatoryParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Signature
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEquipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportHandlingUnit
from ubl.models.common.ubl_common_aggregate_components_2_5 import ValidityPeriod
from ubl.models.common.ubl_common_basic_components_2_5 import AttributeId
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CommodityCode
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import DeclaredCustomsValueAmount
from ubl.models.common.ubl_common_basic_components_2_5 import DeclaredStatisticsValueAmount
from ubl.models.common.ubl_common_basic_components_2_5 import DeliveryInstructions
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import EndTime
from ubl.models.common.ubl_common_basic_components_2_5 import ExportReasonCode
from ubl.models.common.ubl_common_basic_components_2_5 import ExportTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import FullnessIndicationCode
from ubl.models.common.ubl_common_basic_components_2_5 import GrossVolumeMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import GrossWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import LatestPickupDate
from ubl.models.common.ubl_common_basic_components_2_5 import LoadingLengthMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Measure
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NetVolumeMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import NetWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import PackQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import PackageLevelCode
from ubl.models.common.ubl_common_basic_components_2_5 import PackingMaterial
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationDate
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceId
from ubl.models.common.ubl_common_basic_components_2_5 import SpecialInstructions
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StartTime
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import SummaryDescription
from ubl.models.common.ubl_common_basic_components_2_5 import TotalGoodsItemQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TotalInvoiceAmount
from ubl.models.common.ubl_common_basic_components_2_5 import TotalPackageQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TotalTransportHandlingUnitQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TraceId
from ubl.models.common.ubl_common_basic_components_2_5 import TransportEquipmentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TransportModeCode
from ubl.models.common.ubl_common_basic_components_2_5 import ValueAmount
from ubl.models.maindoc.ubl_export_customs_declaration_2_5 import ExportCustomsDeclaration
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ExportCustomsDeclaration(
    id=Id(
        value='exi000073'
    ),
    issue_date=IssueDate(
        value=XmlDate(2019, 3, 18)
    ),
    export_type_code=ExportTypeCode(
        value='20'
    ),
    export_reason_code=ExportReasonCode(
        value='EXA'
    ),
    exporter_party=ExporterParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='8596'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Gedevang Mejeri'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Stribevangen'
                ),
            ),
            building_number=BuildingNumber(
                value='89'
            ),
            city_name=(
                CityName(
                    value='Gedser'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='4874'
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
                    value='45789034'
                )
            ),
        ),
        agent_party=AgentParty(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='DK10035643',
                        scheme_id='Skat.dk'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Told Service A/S'
                    )
                ),
            ),
            postal_address=PostalAddress(
                street_name=(
                    StreetName(
                        value='Vesterbrogade'
                    ),
                ),
                building_number=BuildingNumber(
                    value='78'
                ),
                city_name=(
                    CityName(
                        value='København K'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='1258'
                    ),
                )
            )
        )
    ),
    customs_declaration=CustomsDeclaration(
        id=Id(
            value='exi000073'
        ),
        validity_period=ValidityPeriod(
            start_date=StartDate(
                value=XmlDate(2019, 3, 18)
            ),
            end_date=EndDate(
                value=XmlDate(2019, 3, 18)
            )
        ),
        shipment=Shipment(
            id=Id(
                value='ffi000861'
            ),
            special_instructions=(
                SpecialInstructions(
                    value='Test'
                ),
            ),
            consignment=(
                Consignment(
                    id=Id(
                        value='1'
                    ),
                    summary_description=(
                        SummaryDescription(
                            value='1 other'
                        ),
                    ),
                    total_invoice_amount=TotalInvoiceAmount(
                        value=Decimal('10500.00'),
                        currency_id='EUR'
                    ),
                    gross_weight_measure=GrossWeightMeasure(
                        value=Decimal('88.00'),
                        unit_code='KGM'
                    ),
                    net_weight_measure=NetWeightMeasure(
                        value=Decimal('76.00'),
                        unit_code='KGM'
                    ),
                    gross_volume_measure=GrossVolumeMeasure(
                        value=Decimal('0.336'),
                        unit_code='MTQ'
                    ),
                    net_volume_measure=NetVolumeMeasure(
                        value=Decimal('0.336000'),
                        unit_code='MTQ'
                    ),
                    loading_length_measure=LoadingLengthMeasure(
                        value=Decimal(0),
                        unit_code='MTR'
                    ),
                    sequence_id=SequenceId(
                        value='204'
                    ),
                    total_goods_item_quantity=TotalGoodsItemQuantity(
                        value=Decimal(2),
                        unit_code='EA'
                    ),
                    total_transport_handling_unit_quantity=TotalTransportHandlingUnitQuantity(
                        value=Decimal(1),
                        unit_code='EA'
                    ),
                    delivery_instructions=(
                        DeliveryInstructions(
                            value='Test'
                        ),
                    ),
                    requested_pickup_transport_event=RequestedPickupTransportEvent(
                        location=Location(
                            address=Address(
                                street_name=(
                                    StreetName(
                                        value='Stribevangen'
                                    ),
                                ),
                                building_number=BuildingNumber(
                                    value='89'
                                ),
                                city_name=(
                                    CityName(
                                        value='Gedser'
                                    ),
                                ),
                                postal_zone=(
                                    PostalZone(
                                        value='4874'
                                    ),
                                ),
                                country=Country(
                                    identification_code=IdentificationCode(
                                        value='DK'
                                    )
                                )
                            )
                        ),
                        period=(
                            Period(
                                start_date=StartDate(
                                    value=XmlDate(2016, 8, 2)
                                ),
                                start_time=StartTime(
                                    value=XmlTime(7, 0, 0, 0, 0)
                                ),
                                end_date=EndDate(
                                    value=XmlDate(2016, 8, 2)
                                ),
                                end_time=EndTime(
                                    value=XmlTime(15, 30, 0, 0, 0)
                                )
                            ),
                        )
                    ),
                    requested_delivery_transport_event=RequestedDeliveryTransportEvent(
                        location=Location(
                            address=Address(
                                street_name=(
                                    StreetName(
                                        value='Marken'
                                    ),
                                ),
                                building_number=BuildingNumber(
                                    value='13'
                                ),
                                city_name=(
                                    CityName(
                                        value='Bergen'
                                    ),
                                ),
                                postal_zone=(
                                    PostalZone(
                                        value='5017'
                                    ),
                                ),
                                country=Country(
                                    identification_code=IdentificationCode(
                                        value='NO'
                                    )
                                )
                            )
                        ),
                        period=(
                            Period(
                                start_date=StartDate(
                                    value=XmlDate(2017, 3, 30)
                                )
                            ),
                        )
                    ),
                    original_departure_country=OriginalDepartureCountry(
                        identification_code=IdentificationCode(
                            value='DK'
                        )
                    ),
                    delivery_terms=DeliveryTerms(
                        id=Id(
                            value='FCA'
                        ),
                        delivery_location=DeliveryLocation(
                            name=Name(
                                value='9000'
                            )
                        )
                    ),
                    main_carriage_shipment_stage=(
                        MainCarriageShipmentStage(
                            transport_mode_code=TransportModeCode(
                                value='3'
                            )
                        ),
                    ),
                    transport_handling_unit=(
                        TransportHandlingUnit(
                            total_package_quantity=TotalPackageQuantity(
                                value=Decimal(1),
                                unit_code='EA'
                            ),
                            transport_equipment=(
                                TransportEquipment(
                                    transport_equipment_type_code=TransportEquipmentTypeCode(
                                        value='AD'
                                    ),
                                    fullness_indication_code=FullnessIndicationCode(
                                        value='FTL'
                                    )
                                ),
                            ),
                            package=(
                                Package(
                                    id=Id(
                                        value='FLGS339241'
                                    ),
                                    quantity=Quantity(
                                        value=Decimal(1),
                                        unit_code='EA'
                                    ),
                                    package_level_code=PackageLevelCode(
                                        value='NoStacking'
                                    ),
                                    packing_material=(
                                        PackingMaterial(
                                            value='other'
                                        ),
                                    ),
                                    trace_id=TraceId(
                                        value='STD14037'
                                    ),
                                    goods_item=(
                                        GoodsItem(
                                            id=Id(
                                                value='636257218904553192'
                                            ),
                                            description=(
                                                Description(
                                                    value='Kløver Økologis gedeost 15%'
                                                ),
                                            ),
                                            declared_customs_value_amount=DeclaredCustomsValueAmount(
                                                value=Decimal('0.00'),
                                                currency_id='EUR'
                                            ),
                                            declared_statistics_value_amount=DeclaredStatisticsValueAmount(
                                                value=Decimal('10050.00'),
                                                currency_id='DKK'
                                            ),
                                            value_amount=ValueAmount(
                                                value=Decimal('10500.00'),
                                                currency_id='DKK'
                                            ),
                                            quantity=Quantity(
                                                value=Decimal('150.00'),
                                                unit_code='KGM'
                                            ),
                                            trace_id=TraceId(
                                                value='STD14037'
                                            ),
                                            item=(
                                                Item(
                                                    description=(
                                                        Description(
                                                            value='Kløver Økologisk gedeost 15%'
                                                        ),
                                                    ),
                                                    pack_quantity=PackQuantity(
                                                        value=Decimal(1),
                                                        unit_code='EA'
                                                    ),
                                                    name=(
                                                        Name(
                                                            value='Gedesby Øko-ost'
                                                        ),
                                                    ),
                                                    sellers_item_identification=SellersItemIdentification(
                                                        id=Id(
                                                            value='100700011021'
                                                        )
                                                    ),
                                                    origin_country=OriginCountry(
                                                        identification_code=IdentificationCode(
                                                            value='DK'
                                                        )
                                                    ),
                                                    commodity_classification=(
                                                        CommodityClassification(
                                                            commodity_code=CommodityCode(
                                                                value='84195000'
                                                            )
                                                        ),
                                                    )
                                                ),
                                            ),
                                            despatch=Despatch(
                                                id=Id(
                                                    value='FLGS339241'
                                                )
                                            )
                                        ),
                                    ),
                                    measurement_dimension=(
                                        MeasurementDimension(
                                            attribute_id=AttributeId(
                                                value='OuterHeight'
                                            ),
                                            measure=Measure(
                                                value=Decimal(70),
                                                unit_code='CMT'
                                            )
                                        ),
                                        MeasurementDimension(
                                            attribute_id=AttributeId(
                                                value='OuterWidth'
                                            ),
                                            measure=Measure(
                                                value=Decimal(60),
                                                unit_code='CMT'
                                            )
                                        ),
                                        MeasurementDimension(
                                            attribute_id=AttributeId(
                                                value='OuterDepth'
                                            ),
                                            measure=Measure(
                                                value=Decimal(80),
                                                unit_code='CMT'
                                            )
                                        ),
                                        MeasurementDimension(
                                            attribute_id=AttributeId(
                                                value='GrossVolumen'
                                            ),
                                            measure=Measure(
                                                value=Decimal('0.336'),
                                                unit_code='MTQ'
                                            )
                                        ),
                                        MeasurementDimension(
                                            attribute_id=AttributeId(
                                                value='GrossWeight'
                                            ),
                                            measure=Measure(
                                                value=Decimal(88),
                                                unit_code='KGM'
                                            )
                                        ),
                                    ),
                                    pickup=Pickup(
                                        latest_pickup_date=LatestPickupDate(
                                            value=XmlDate(2016, 8, 2)
                                        )
                                    ),
                                    despatch=Despatch(
                                        id=Id(
                                            value='28833-2661-144'
                                        )
                                    )
                                ),
                            )
                        ),
                    )
                ),
            )
        ),
        customs_exit_office_location=CustomsExitOfficeLocation(
            id=Id(
                value='DK003102',
                scheme_id='locode'
            ),
            address=Address(
                street_name=(
                    StreetName(
                        value='Dalsagervej'
                    ),
                ),
                building_number=BuildingNumber(
                    value='7'
                ),
                city_name=(
                    CityName(
                        value='Hirtshals'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='9850 '
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            )
        ),
        consignor_party=ConsignorParty(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='8596'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Gedevang Mejeri'
                    )
                ),
            ),
            postal_address=PostalAddress(
                street_name=(
                    StreetName(
                        value='Stribevangen'
                    ),
                ),
                building_number=BuildingNumber(
                    value='89'
                ),
                city_name=(
                    CityName(
                        value='Gedser'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='4874'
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
                        value='45789034'
                    ),
                    registration_date=RegistrationDate(
                        value=XmlDate(1957, 8, 13)
                    )
                ),
            )
        ),
        consignee_party=ConsigneeParty(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='STD14037'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Coop Extra Bergen'
                    )
                ),
            ),
            postal_address=PostalAddress(
                street_name=(
                    StreetName(
                        value='Marken'
                    ),
                ),
                building_number=BuildingNumber(
                    value='13'
                ),
                city_name=(
                    CityName(
                        value='Bergen'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='5017'
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='NO'
                    )
                )
            ),
            party_legal_entity=(
                PartyLegalEntity(
                    company_id=CompanyId(
                        value='945030345'
                    )
                ),
            ),
            contact=Contact(
                id=Id(
                    value='1928'
                ),
                name=Name(
                    value='*ULLA GJERSTRUP'
                )
            )
        ),
        customs_party=CustomsParty(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='DK003102'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Toldstyrelsen'
                    )
                ),
            ),
            postal_address=PostalAddress(
                street_name=(
                    StreetName(
                        value='Slet Parkvej'
                    ),
                ),
                building_number=BuildingNumber(
                    value='1'
                ),
                city_name=(
                    CityName(
                        value='Nørre Alslev'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='4840 '
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            )
        ),
        additional_document_reference=(
            AdditionalDocumentReference(
                id=Id(
                    value='34564645'
                )
            ),
        )
    ),
    signature=(
        Signature(
            id=Id(
                value='234664'
            ),
            signatory_party=SignatoryParty(
                party_identification=(
                    PartyIdentification(
                        id=Id(
                            value='8596'
                        )
                    ),
                ),
                party_name=(
                    PartyName(
                        name=Name(
                            value='Gedevang Mejeri'
                        )
                    ),
                ),
                postal_address=PostalAddress(
                    street_name=(
                        StreetName(
                            value='Stribevangen'
                        ),
                    ),
                    building_number=BuildingNumber(
                        value='89'
                    ),
                    city_name=(
                        CityName(
                            value='Gedser'
                        ),
                    ),
                    postal_zone=(
                        PostalZone(
                            value='4874'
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
                            value='45789034'
                        )
                    ),
                )
            )
        ),
    )
)
