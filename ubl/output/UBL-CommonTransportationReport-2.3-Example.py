from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Address
from ubl.models.common.ubl_common_aggregate_components_2_5 import CommodityClassification
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import EstimatedArrivalTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import FinalDestinationCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import FirstArrivalPortLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import Location
from ubl.models.common.ubl_common_aggregate_components_2_5 import MainCarriageShipmentStage
from ubl.models.common.ubl_common_aggregate_components_2_5 import MaritimeTransport
from ubl.models.common.ubl_common_aggregate_components_2_5 import MeasurementDimension
from ubl.models.common.ubl_common_aggregate_components_2_5 import OfficeOfEntryLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginalDepartureCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PlannedDeliveryTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import PlannedPickupTransportEvent
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReporterParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReportingLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransitCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEquipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportHandlingUnit
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportMeans
from ubl.models.common.ubl_common_basic_components_2_5 import AttributeId
from ubl.models.common.ubl_common_basic_components_2_5 import CargoTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CommodityCode
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentStatusCode
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import FullnessIndicationCode
from ubl.models.common.ubl_common_basic_components_2_5 import GrossVolumeMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import GrossWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import HazardousRiskIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import JourneyId
from ubl.models.common.ubl_common_basic_components_2_5 import LocationTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Measure
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import OccurrenceDate
from ubl.models.common.ubl_common_basic_components_2_5 import OccurrenceTime
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import PowerIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import RefrigeratedIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationNationalityId
from ubl.models.common.ubl_common_basic_components_2_5 import ReturnabilityIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import ShipmentStageTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import ShippingMarks
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import Telephone
from ubl.models.common.ubl_common_basic_components_2_5 import TotalGoodsItemQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TotalTransportHandlingUnitQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TransportEquipmentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TransportHandlingUnitTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TransportModeCode
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import VersionId
from ubl.models.common.ubl_common_basic_components_2_5 import VesselId
from ubl.models.common.ubl_common_basic_components_2_5 import VesselName
from ubl.models.maindoc.ubl_common_transportation_report_2_5 import CommonTransportationReport
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = CommonTransportationReport(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    customization_id=CustomizationId(
        value='Common Framework'
    ),
    profile_id=ProfileId(
        value='ENS'
    ),
    id=Id(
        value='224087496582335'
    ),
    issue_date=IssueDate(
        value=XmlDate(2013, 5, 8)
    ),
    issue_time=IssueTime(
        value=XmlTime(10, 15, 0, 0, 120)
    ),
    document_status_code=DocumentStatusCode(
        value='NotConfirmed'
    ),
    version_id=VersionId(
        value='1'
    ),
    reporter_party=ReporterParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='4058673827641',
                    scheme_name='GLN',
                    scheme_agency_name='GS1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='D2D GmbH'
                )
            ),
        ),
        contact=Contact(
            name=Name(
                value='SomeName'
            ),
            telephone=Telephone(
                value='+49450557000'
            ),
            electronic_mail=ElectronicMail(
                value='SomeName@d2d.de'
            )
        )
    ),
    sender_party=SenderParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Declarant Inc'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Declarant Street'
                ),
            ),
            city_name=(
                CityName(
                    value='Declarant City'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='Declarant Post Code'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DE'
                )
            )
        ),
        contact=Contact(
            name=Name(
                value='SomeName'
            ),
            telephone=Telephone(
                value='+49450557000'
            ),
            electronic_mail=ElectronicMail(
                value='SomeName@d2d.de'
            )
        )
    ),
    receiver_party=ReceiverParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='4058675698641',
                    scheme_name='GLN',
                    scheme_agency_name='GS1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Lisboa Harbour'
                )
            ),
        )
    ),
    reporting_location=ReportingLocation(
        address=Address(
            street_name=(
                StreetName(
                    value='Declarant Street'
                ),
            ),
            city_name=(
                CityName(
                    value='Declarant City'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='Declarant Post Code'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='DE'
                )
            )
        )
    ),
    shipment=Shipment(
        consignment=(
            Consignment(
                id=Id(
                    value='7365566156191234567',
                    scheme_name='GINC',
                    scheme_agency_name='GS1'
                ),
                gross_weight_measure=GrossWeightMeasure(
                    value=Decimal(600),
                    unit_code='KGM'
                ),
                total_goods_item_quantity=TotalGoodsItemQuantity(
                    value=Decimal(1500)
                ),
                total_transport_handling_unit_quantity=TotalTransportHandlingUnitQuantity(
                    value=Decimal(2)
                ),
                planned_pickup_transport_event=PlannedPickupTransportEvent(
                    location=Location(
                        id=Id(
                            value='MAPTM',
                            scheme_name='LOCODE',
                            scheme_agency_name='UN'
                        ),
                        address=Address(
                            city_name=(
                                CityName(
                                    value='Tanger'
                                ),
                            ),
                            country=Country(
                                identification_code=IdentificationCode(
                                    value='MA'
                                )
                            )
                        )
                    )
                ),
                planned_delivery_transport_event=PlannedDeliveryTransportEvent(
                    location=Location(
                        id=Id(
                            value='ITGOA',
                            scheme_name='LOCODE',
                            scheme_agency_name='UN'
                        ),
                        address=Address(
                            country=Country(
                                identification_code=IdentificationCode(
                                    value='IT'
                                )
                            )
                        )
                    )
                ),
                consignee_party=ConsigneeParty(
                    party_name=(
                        PartyName(
                            name=Name(
                                value='Consignee W'
                            )
                        ),
                    ),
                    postal_address=PostalAddress(
                        street_name=(
                            StreetName(
                                value='Consignee W Street'
                            ),
                        ),
                        city_name=(
                            CityName(
                                value='Munich'
                            ),
                        ),
                        postal_zone=(
                            PostalZone(
                                value='231'
                            ),
                        ),
                        country=Country(
                            identification_code=IdentificationCode(
                                value='DE'
                            )
                        )
                    )
                ),
                consignor_party=ConsignorParty(
                    party_identification=(
                        PartyIdentification(
                            id=Id(
                                value='4058673827000',
                                scheme_name='GLN',
                                scheme_agency_name='GS1'
                            )
                        ),
                    ),
                    party_name=(
                        PartyName(
                            name=Name(
                                value='Disfruta'
                            )
                        ),
                    ),
                    contact=Contact(
                        name=Name(
                            value='SomeName'
                        ),
                        telephone=Telephone(
                            value='+212687878763'
                        ),
                        electronic_mail=ElectronicMail(
                            value='SomeName@disfruta.ma'
                        )
                    )
                ),
                original_departure_country=OriginalDepartureCountry(
                    identification_code=IdentificationCode(
                        value='MA'
                    )
                ),
                final_destination_country=FinalDestinationCountry(
                    identification_code=IdentificationCode(
                        value='DE'
                    )
                ),
                transit_country=(
                    TransitCountry(
                        identification_code=IdentificationCode(
                            value='IT'
                        )
                    ),
                    TransitCountry(
                        identification_code=IdentificationCode(
                            value='AT'
                        )
                    ),
                ),
                main_carriage_shipment_stage=(
                    MainCarriageShipmentStage(
                        shipment_stage_type_code=ShipmentStageTypeCode(
                            value='1'
                        ),
                        transport_mode_code=TransportModeCode(
                            value='1'
                        ),
                        transport_means=TransportMeans(
                            journey_id=JourneyId(
                                value='00344'
                            ),
                            registration_nationality_id=RegistrationNationalityId(
                                value='IT'
                            ),
                            maritime_transport=MaritimeTransport(
                                vessel_id=VesselId(
                                    value='3852664'
                                ),
                                vessel_name=VesselName(
                                    value='Vessel Name'
                                )
                            )
                        ),
                        estimated_arrival_transport_event=EstimatedArrivalTransportEvent(
                            occurrence_date=OccurrenceDate(
                                value=XmlDate(2013, 5, 25)
                            ),
                            occurrence_time=OccurrenceTime(
                                value=XmlTime(18, 0, 0, 0, 60)
                            ),
                            location=Location(
                                id=Id(
                                    value='ITGOA',
                                    scheme_name='UNLOCODE'
                                ),
                                location_type_code=LocationTypeCode(
                                    value='24'
                                ),
                                address=Address(
                                    country=Country(
                                        identification_code=IdentificationCode(
                                            value='IT'
                                        )
                                    )
                                )
                            )
                        )
                    ),
                ),
                transport_handling_unit=(
                    TransportHandlingUnit(
                        id=Id(
                            value='CON_THU_1'
                        ),
                        transport_handling_unit_type_code=TransportHandlingUnitTypeCode(
                            value='4'
                        ),
                        hazardous_risk_indicator=HazardousRiskIndicator(
                            value=False
                        ),
                        shipping_marks=(
                            ShippingMarks(
                                value='Agricultural products'
                            ),
                        ),
                        transport_equipment=(
                            TransportEquipment(
                                id=Id(
                                    value='BFCU4040001',
                                    scheme_name='bic'
                                ),
                                transport_equipment_type_code=TransportEquipmentTypeCode(
                                    value='CN'
                                ),
                                fullness_indication_code=FullnessIndicationCode(
                                    value='1'
                                ),
                                returnability_indicator=ReturnabilityIndicator(
                                    value=True
                                ),
                                refrigerated_indicator=RefrigeratedIndicator(
                                    value=True
                                ),
                                description=(
                                    Description(
                                        value='Should have a temperature between 2-4 degrees celcius'
                                    ),
                                ),
                                gross_weight_measure=GrossWeightMeasure(
                                    value=Decimal(25000),
                                    unit_code='KGM'
                                ),
                                gross_volume_measure=GrossVolumeMeasure(
                                    value=Decimal(39),
                                    unit_code='MTQ'
                                ),
                                power_indicator=PowerIndicator(
                                    value=True
                                ),
                                measurement_dimension=(
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Length'
                                        ),
                                        measure=Measure(
                                            value=Decimal('6.1'),
                                            unit_code='MTR'
                                        )
                                    ),
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Height'
                                        ),
                                        measure=Measure(
                                            value=Decimal('2.6'),
                                            unit_code='MTR'
                                        )
                                    ),
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Width'
                                        ),
                                        measure=Measure(
                                            value=Decimal('2.44'),
                                            unit_code='MTR'
                                        )
                                    ),
                                ),
                                goods_item=(
                                    GoodsItem(
                                        item=(
                                            Item(
                                                commodity_classification=(
                                                    CommodityClassification(
                                                        cargo_type_code=CargoTypeCode(
                                                            value='14'
                                                        ),
                                                        commodity_code=CommodityCode(
                                                            value='8'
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
                    TransportHandlingUnit(
                        id=Id(
                            value='CON_THU_2'
                        ),
                        transport_handling_unit_type_code=TransportHandlingUnitTypeCode(
                            value='4'
                        ),
                        hazardous_risk_indicator=HazardousRiskIndicator(
                            value=False
                        ),
                        shipping_marks=(
                            ShippingMarks(
                                value='Agricultural products'
                            ),
                        ),
                        transport_equipment=(
                            TransportEquipment(
                                id=Id(
                                    value='BFCU4040002',
                                    scheme_name='bic'
                                ),
                                transport_equipment_type_code=TransportEquipmentTypeCode(
                                    value='CN'
                                ),
                                fullness_indication_code=FullnessIndicationCode(
                                    value='1'
                                ),
                                returnability_indicator=ReturnabilityIndicator(
                                    value=True
                                ),
                                refrigerated_indicator=RefrigeratedIndicator(
                                    value=True
                                ),
                                description=(
                                    Description(
                                        value='Should have a temperature between 2-4 degrees celcius'
                                    ),
                                ),
                                gross_weight_measure=GrossWeightMeasure(
                                    value=Decimal(25000),
                                    unit_code='KGM'
                                ),
                                gross_volume_measure=GrossVolumeMeasure(
                                    value=Decimal(39),
                                    unit_code='MTQ'
                                ),
                                power_indicator=PowerIndicator(
                                    value=True
                                ),
                                measurement_dimension=(
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Length'
                                        ),
                                        measure=Measure(
                                            value=Decimal('6.1'),
                                            unit_code='MTR'
                                        )
                                    ),
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Height'
                                        ),
                                        measure=Measure(
                                            value=Decimal('2.6'),
                                            unit_code='MTR'
                                        )
                                    ),
                                    MeasurementDimension(
                                        attribute_id=AttributeId(
                                            value='Width'
                                        ),
                                        measure=Measure(
                                            value=Decimal('2.44'),
                                            unit_code='MTR'
                                        )
                                    ),
                                ),
                                goods_item=(
                                    GoodsItem(
                                        item=(
                                            Item(
                                                commodity_classification=(
                                                    CommodityClassification(
                                                        cargo_type_code=CargoTypeCode(
                                                            value='14'
                                                        ),
                                                        commodity_code=CommodityCode(
                                                            value='8'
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
                ),
                first_arrival_port_location=FirstArrivalPortLocation(
                    id=Id(
                        value='ITGOA',
                        scheme_name='UNLOCODE'
                    ),
                    location_type_code=LocationTypeCode(
                        value='41'
                    ),
                    address=Address(
                        country=Country(
                            identification_code=IdentificationCode(
                                value='IT'
                            )
                        )
                    )
                ),
                office_of_entry_location=OfficeOfEntryLocation(
                    id=Id(
                        value='DE000396'
                    ),
                    location_type_code=LocationTypeCode(
                        value='41'
                    ),
                    address=Address(
                        country=Country(
                            identification_code=IdentificationCode(
                                value='DE'
                            )
                        )
                    )
                )
            ),
        )
    ),
    document_reference=(
        DocumentReference(
            id=Id(
                value='224087496582335'
            ),
            document_type_code=DocumentTypeCode(
                value='704'
            )
        ),
    )
)
