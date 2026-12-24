from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import DocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import Person
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import ReceiverParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import ResponsibleParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import SenderParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Shipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import ShipmentDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEquipment
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportHandlingUnit
from ubl.models.common.ubl_common_aggregate_components_2_5 import VerifiedGrossMass
from ubl.models.common.ubl_common_aggregate_components_2_5 import WeighingParty
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentDescription
from ubl.models.common.ubl_common_basic_components_2_5 import DocumentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import FamilyName
from ubl.models.common.ubl_common_basic_components_2_5 import FirstName
from ubl.models.common.ubl_common_basic_components_2_5 import FullnessIndicationCode
from ubl.models.common.ubl_common_basic_components_2_5 import GrossMassMeasure
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IndustryClassificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import RoleCode
from ubl.models.common.ubl_common_basic_components_2_5 import SizeTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import TransportEquipmentTypeCode
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import WeighingDate
from ubl.models.common.ubl_common_basic_components_2_5 import WeighingDeviceId
from ubl.models.common.ubl_common_basic_components_2_5 import WeighingDeviceType
from ubl.models.common.ubl_common_basic_components_2_5 import WeighingMethodCode
from ubl.models.common.ubl_common_basic_components_2_5 import WeighingTime
from ubl.models.common.ubl_common_basic_components_2_5 import WeightStatementTypeCode
from ubl.models.maindoc.ubl_weight_statement_2_5 import WeightStatement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = WeightStatement(
    ublversion_id=UblversionId(
        value='2.2'
    ),
    id=Id(
        value='GOA294107'
    ),
    issue_date=IssueDate(
        value=XmlDate(2016, 11, 3)
    ),
    issue_time=IssueTime(
        value=XmlTime(9, 30, 0, 0, 0)
    ),
    weight_statement_type_code=WeightStatementTypeCode(
        value='749',
        list_id='UN/ECE 1001',
        list_agency_id='6',
        list_version_id='d16a'
    ),
    sender_party=SenderParty(
        endpoint_id=EndpointId(
            value='1234567987654',
            scheme_id='GLN',
            scheme_agency_id='9'
        ),
        industry_classification_code=(
            IndustryClassificationCode(
                value='CA',
                list_id='UN/ECE 3035',
                list_agency_id='6'
            ),
        ),
        party_identification=(
            PartyIdentification(
                id=Id(
                    value='XXX',
                    scheme_id='LINES',
                    scheme_name='SMDG master liner code list',
                    scheme_agency_id='306',
                    scheme_agency_name='SMDG'
                )
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='ACME Ltd.'
                )
            ),
        ),
        postal_address=PostalAddress(
            street_name=(
                StreetName(
                    value='One Hundred Road'
                ),
            ),
            building_number=BuildingNumber(
                value='100'
            ),
            city_name=(
                CityName(
                    value='London'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='GB'
                )
            )
        )
    ),
    receiver_party=ReceiverParty(
        endpoint_id=EndpointId(
            value='9994567987654',
            scheme_id='GLN',
            scheme_agency_id='9'
        ),
        industry_classification_code=(
            IndustryClassificationCode(
                value='TR',
                list_id='UN/ECE 3035',
                list_agency_id='6'
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='La Spezia Container Terminal'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='La Spezia'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='IT'
                )
            )
        )
    ),
    weighing_party=WeighingParty(
        industry_classification_code=(
            IndustryClassificationCode(
                value='WPA',
                list_id='UN/ECE 3035',
                list_agency_id='6'
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='LEONARDO'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='La Spezia'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='IT'
                )
            )
        ),
        person=(
            Person(
                first_name=FirstName(
                    value='GIORGIO'
                ),
                family_name=FamilyName(
                    value='VERDI'
                ),
                role_code=RoleCode(
                    value='BN',
                    list_id='UN/ECE 3139',
                    list_agency_id='6'
                )
            ),
        )
    ),
    responsible_party=ResponsibleParty(
        industry_classification_code=(
            IndustryClassificationCode(
                value='SPC',
                list_id='UN/ECE 3035',
                list_agency_id='6'
            ),
        ),
        party_name=(
            PartyName(
                name=Name(
                    value='LEONARDO'
                )
            ),
        ),
        postal_address=PostalAddress(
            city_name=(
                CityName(
                    value='La Spezia'
                ),
            ),
            country=Country(
                identification_code=IdentificationCode(
                    value='IT'
                )
            )
        ),
        person=(
            Person(
                first_name=FirstName(
                    value='STEFANO'
                ),
                family_name=FamilyName(
                    value='ROSSI'
                ),
                role_code=RoleCode(
                    value='RP',
                    list_id='UN/ECE 3139',
                    list_agency_id='6'
                )
            ),
        )
    ),
    shipment=Shipment(
        id=Id(
            value='123456'
        ),
        transport_handling_unit=(
            TransportHandlingUnit(
                transport_equipment=(
                    TransportEquipment(
                        id=Id(
                            value='TRHU1652173',
                            scheme_id='ISO 6346',
                            scheme_agency_id='5'
                        ),
                        transport_equipment_type_code=TransportEquipmentTypeCode(
                            value='CN',
                            list_id='UN/ECE 8053',
                            list_agency_id='6'
                        ),
                        size_type_code=SizeTypeCode(
                            value='22G1',
                            list_id='ISO 6346',
                            list_agency_id='5'
                        ),
                        fullness_indication_code=FullnessIndicationCode(
                            value='5',
                            list_id='UN/ECE 8169',
                            list_agency_id='6'
                        ),
                        verified_gross_mass=VerifiedGrossMass(
                            id=Id(
                                value='123'
                            ),
                            weighing_date=WeighingDate(
                                value=XmlDate(2016, 11, 1)
                            ),
                            weighing_time=WeighingTime(
                                value=XmlTime(0, 30, 0, 0, 0)
                            ),
                            weighing_method_code=WeighingMethodCode(
                                value='SM1',
                                list_id='IMO SOLAS',
                                list_agency_id='54'
                            ),
                            weighing_device_id=WeighingDeviceId(
                                value='TS12345'
                            ),
                            weighing_device_type=WeighingDeviceType(
                                value='Truck Scale'
                            ),
                            gross_mass_measure=GrossMassMeasure(
                                value=Decimal(25730),
                                unit_code='KGM'
                            ),
                            document_reference=(
                                DocumentReference(
                                    id=Id(
                                        value='W123'
                                    ),
                                    issue_date=IssueDate(
                                        value=XmlDate(2016, 11, 2)
                                    ),
                                    document_type_code=DocumentTypeCode(
                                        value='SM1',
                                        list_id='VGM',
                                        list_agency_id='306',
                                        list_agency_name='SMDG'
                                    ),
                                    document_description=(
                                        DocumentDescription(
                                            value='Certificate for determination of VGM according to method 1'
                                        ),
                                    )
                                ),
                            )
                        )
                    ),
                ),
                shipment_document_reference=(
                    ShipmentDocumentReference(
                        id=Id(
                            value='GOA294107'
                        ),
                        document_type_code=DocumentTypeCode(
                            value='BN',
                            list_id='UN/ECE 1153',
                            list_agency_id='6'
                        )
                    ),
                )
            ),
        )
    )
)
