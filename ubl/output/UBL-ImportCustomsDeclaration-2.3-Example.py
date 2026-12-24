from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AdditionalDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import AgentParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import AirTransport
from ubl.models.common.ubl_common_aggregate_components_2_5 import CommodityClassification
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsigneeParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ConsignorParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import ContainingPackage
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsDeclaration
from ubl.models.common.ubl_common_aggregate_components_2_5 import CustomsParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Delivery
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryTerms
from ubl.models.common.ubl_common_aggregate_components_2_5 import ExportCountry
from ubl.models.common.ubl_common_aggregate_components_2_5 import FirstArrivalPortLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import GoodsItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import ImporterParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import Language
from ubl.models.common.ubl_common_aggregate_components_2_5 import NotifierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import Pickup
from ubl.models.common.ubl_common_aggregate_components_2_5 import PickupLocation
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import PreviousCustomsDeclaration
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ShipmentStage
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportMeans
from ubl.models.common.ubl_common_basic_components_2_5 import AircraftId
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import ContainerizedIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CustomsProcedureCode
from ubl.models.common.ubl_common_basic_components_2_5 import DeclaredStatisticsValueAmount
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import GrossWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import ItemClassificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import LocationTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import NatureOfTransactionCode
from ubl.models.common.ubl_common_basic_components_2_5 import NetWeightMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import PackagingTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import PreferenceCriterionCode
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationNationalityId
from ubl.models.common.ubl_common_basic_components_2_5 import SequenceNumberId
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import SubTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TotalGoodsItemQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TotalPackagesQuantity
from ubl.models.common.ubl_common_basic_components_2_5 import TransportModeCode
from ubl.models.common.ubl_common_basic_components_2_5 import TypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import ValueAmount
from ubl.models.common.ubl_common_extension_components_2_5 import ExtensionContent
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextension
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextensions
from ubl.models.maindoc.ubl_import_customs_declaration_2_5 import ImportCustomsDeclaration
from xsdata.formats.dataclass.models.generics import AnyElement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = ImportCustomsDeclaration(
    ublextensions=Ublextensions(
        ublextension=(
            Ublextension(
                extension_content=ExtensionContent(
                    other_element=AnyElement(
                        qname='{http://tulli.fi/schema/external/itu/dme/v1}FunctionCode',
                        text='9'
                    )
                )
            ),
        )
    ),
    id=Id(
        value='10158209175014500'
    ),
    issue_date=IssueDate(
        value=XmlDate(2013, 8, 29)
    ),
    issue_time=IssueTime(
        value=XmlTime(11, 32, 0, 0, 0)
    ),
    type_code=TypeCode(
        value='X'
    ),
    sub_type_code=SubTypeCode(
        value='IM'
    ),
    nature_of_transaction_code=NatureOfTransactionCode(
        value='11'
    ),
    importer_party=ImporterParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='FI1234567-1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Elektroniikka Oy'
                )
            ),
        ),
        language=Language(
            id=Id(
                value='fi'
            )
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Vastuskatu 12'
                ),
            ),
            city_name=(
                CityName(
                    value='Helsinki'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='00140'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='FI'
                )
            )
        ),
        agent_party=AgentParty(
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='FI1234569-8'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Huolitsija Oy'
                    )
                ),
            ),
            contact=Contact(
                name=Name(
                    value='Tuula Tullaaja 02 13 4567'
                )
            )
        )
    ),
    consignor_party=ConsignorParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='FI1234567-1'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='Elektroniikka Oy'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Vastuskatu 12'
                ),
            ),
            city_name=(
                CityName(
                    value='Helsinki'
                ),
            ),
            postal_zone=(
                PostalZone(
                    value='00140'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='FI'
                )
            )
        )
    ),
    consignee_party=ConsigneeParty(
        party_name=(
            PartyName(
                name=Name(
                    value='Yang Mei Electronic Ltd'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='Export Str. 143'
                ),
            ),
            city_name=(
                CityName(
                    value='Yang Mei'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='TH'
                )
            )
        )
    ),
    customs_party=CustomsParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='FI0245442-8'
                )
            ),
        )
    ),
    notifier_party=NotifierParty(
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='FI1234567-8'
                )
            ),
        )
    ),
    shipment=Shipment(
        id=Id(
            value='S1'
        ),
        gross_weight_measure=GrossWeightMeasure(
            value=Decimal('1.5'),
            unit_code='KGM'
        ),
        declared_statistics_value_amount=DeclaredStatisticsValueAmount(
            value=Decimal('250.00'),
            currency_id='USD'
        ),
        consignment=(
            Consignment(
                id=Id(
                    value='C1'
                ),
                containerized_indicator=ContainerizedIndicator(
                    value=False
                ),
                total_goods_item_quantity=TotalGoodsItemQuantity(
                    value=Decimal(1)
                ),
                total_packages_quantity=TotalPackagesQuantity(
                    value=Decimal(1)
                ),
                customs_declaration=(
                    CustomsDeclaration(
                        id=Id(
                            value='10158209175014500'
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
                declared_statistics_value_amount=DeclaredStatisticsValueAmount(
                    value=Decimal('182.62'),
                    currency_id='EUR'
                ),
                value_amount=ValueAmount(
                    value=Decimal(250),
                    currency_id='USD'
                ),
                net_weight_measure=NetWeightMeasure(
                    value=Decimal(1),
                    unit_code='KGM'
                ),
                preference_criterion_code=PreferenceCriterionCode(
                    value='100'
                ),
                customs_procedure_code=CustomsProcedureCode(
                    value='1011'
                ),
                item=(
                    Item(
                        description=(
                            Description(
                                value='Kuulokkeita'
                            ),
                        ),
                        commodity_classification=(
                            CommodityClassification(
                                item_classification_code=ItemClassificationCode(
                                    value='8518309590'
                                )
                            ),
                        )
                    ),
                ),
                pickup=Pickup(
                    pickup_location=PickupLocation(
                        id=Id(
                            value='01530'
                        ),
                        location_type_code=LocationTypeCode(
                            value='P'
                        )
                    )
                ),
                containing_package=(
                    ContainingPackage(
                        id=Id(
                            value='YangMei'
                        ),
                        quantity=Quantity(
                            value=Decimal(1)
                        ),
                        packaging_type_code=PackagingTypeCode(
                            value='CT'
                        )
                    ),
                )
            ),
        ),
        shipment_stage=(
            ShipmentStage(
                transport_mode_code=TransportModeCode(
                    value='4'
                ),
                transport_means=TransportMeans(
                    registration_nationality_id=RegistrationNationalityId(
                        value='FI'
                    )
                )
            ),
            ShipmentStage(
                transport_mode_code=TransportModeCode(
                    value='4'
                ),
                transport_means=TransportMeans(
                    registration_nationality_id=RegistrationNationalityId(
                        value='FI'
                    ),
                    air_transport=AirTransport(
                        aircraft_id=AircraftId(
                            value='AY-428 20130623'
                        )
                    )
                )
            ),
        ),
        delivery=Delivery(
            delivery_terms=(
                DeliveryTerms(
                    id=Id(
                        value='FOB'
                    ),
                    delivery_location=DeliveryLocation(
                        name=Name(
                            value='BANGKOK'
                        )
                    )
                ),
            )
        ),
        origin_address=OriginAddress(
            country=Country(
                identification_code=IdentificationCode(
                    value='TH'
                )
            )
        ),
        first_arrival_port_location=FirstArrivalPortLocation(
            id=Id(
                value='FI015300'
            )
        ),
        export_country=ExportCountry(
            identification_code=IdentificationCode(
                value='TH'
            )
        )
    ),
    previous_customs_declaration=PreviousCustomsDeclaration(
        id=Id(
            value='FIRMA000000010'
        )
    ),
    additional_document_reference=(
        AdditionalDocumentReference(
            id=Id(
                value='108-3692468'
            ),
            issue_date=IssueDate(
                value=XmlDate(2013, 6, 23)
            ),
            document_type_code=DocumentTypeCode(
                value='741'
            )
        ),
        AdditionalDocumentReference(
            id=Id(
                value='0665/2003'
            ),
            issue_date=IssueDate(
                value=XmlDate(2013, 6, 23)
            ),
            document_type_code=DocumentTypeCode(
                value='N380'
            )
        ),
    )
)
