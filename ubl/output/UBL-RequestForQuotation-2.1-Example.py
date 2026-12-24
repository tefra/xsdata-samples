from decimal import Decimal
from ubl.models.common.ubl_common_aggregate_components_2_5 import AddressLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contract
from ubl.models.common.ubl_common_aggregate_components_2_5 import ContractDocumentReference
from ubl.models.common.ubl_common_aggregate_components_2_5 import Country
from ubl.models.common.ubl_common_aggregate_components_2_5 import Delivery
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import DeliveryTerms
from ubl.models.common.ubl_common_aggregate_components_2_5 import Item
from ubl.models.common.ubl_common_aggregate_components_2_5 import LineItem
from ubl.models.common.ubl_common_aggregate_components_2_5 import OriginatorCustomerParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import Party
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyIdentification
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyLegalEntity
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyName
from ubl.models.common.ubl_common_aggregate_components_2_5 import PartyTaxScheme
from ubl.models.common.ubl_common_aggregate_components_2_5 import PostalAddress
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestForQuotationLine
from ubl.models.common.ubl_common_aggregate_components_2_5 import RequestedDeliveryPeriod
from ubl.models.common.ubl_common_aggregate_components_2_5 import SellerSupplierParty
from ubl.models.common.ubl_common_aggregate_components_2_5 import TaxScheme
from ubl.models.common.ubl_common_basic_components_2_5 import AddressFormatCode
from ubl.models.common.ubl_common_basic_components_2_5 import BuildingNumber
from ubl.models.common.ubl_common_basic_components_2_5 import CityName
from ubl.models.common.ubl_common_basic_components_2_5 import CompanyId
from ubl.models.common.ubl_common_basic_components_2_5 import CopyIndicator
from ubl.models.common.ubl_common_basic_components_2_5 import CustomerAssignedAccountId
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import EndDate
from ubl.models.common.ubl_common_basic_components_2_5 import EndTime
from ubl.models.common.ubl_common_basic_components_2_5 import EndpointId
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IdentificationCode
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Line
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import Note
from ubl.models.common.ubl_common_basic_components_2_5 import PostalZone
from ubl.models.common.ubl_common_basic_components_2_5 import PricingCurrencyCode
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import Quantity
from ubl.models.common.ubl_common_basic_components_2_5 import RegistrationName
from ubl.models.common.ubl_common_basic_components_2_5 import SpecialTerms
from ubl.models.common.ubl_common_basic_components_2_5 import StartDate
from ubl.models.common.ubl_common_basic_components_2_5 import StartTime
from ubl.models.common.ubl_common_basic_components_2_5 import StreetName
from ubl.models.common.ubl_common_basic_components_2_5 import SubmissionDueDate
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_basic_components_2_5 import Uuid
from ubl.models.maindoc.ubl_request_for_quotation_2_5 import RequestForQuotation
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = RequestForQuotation(
    ublversion_id=UblversionId(
        value='2.1'
    ),
    customization_id=CustomizationId(
        value='OIOUBL-2.1'
    ),
    profile_id=ProfileId(
        value='Procurement-QuoSim-1.0',
        scheme_id='urn:oioubl:id:profileid-1.2',
        scheme_agency_id='320'
    ),
    id=Id(
        value='G867B'
    ),
    copy_indicator=CopyIndicator(
        value=False
    ),
    uuid=Uuid(
        value='93T5G3G5-HYA3-7267-BVG3-GS46SW44WG53'
    ),
    issue_date=IssueDate(
        value=XmlDate(2008, 4, 19)
    ),
    issue_time=IssueTime(
        value=XmlTime(11, 32, 26, 0, 0)
    ),
    submission_due_date=SubmissionDueDate(
        value=XmlDate(2008, 4, 24)
    ),
    note=(
        Note(
            value='Bestilling af computere'
        ),
    ),
    pricing_currency_code=PricingCurrencyCode(
        value='DKK'
    ),
    originator_customer_party=OriginatorCustomerParty(
        party=Party(
            endpoint_id=EndpointId(
                value='5798000416604',
                scheme_id='GLN',
                scheme_agency_id='9'
            ),
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='5798000416604',
                        scheme_id='GLN',
                        scheme_agency_id='9'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Gentofte Kommune'
                    )
                ),
            ),
            postal_address=PostalAddress(
                address_format_code=AddressFormatCode(
                    value='StructuredDK',
                    list_id='urn:oioubl:codelist:addressformatcode-1.1',
                    list_agency_id='320'
                ),
                street_name=(
                    StreetName(
                        value='Bernstorffsvej'
                    ),
                ),
                building_number=BuildingNumber(
                    value='161'
                ),
                city_name=(
                    CityName(
                        value='Charlottenlund'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='2920'
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            ),
            party_tax_scheme=(
                PartyTaxScheme(
                    company_id=CompanyId(
                        value='DK12345678',
                        scheme_id='DK:SE'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='63',
                            scheme_id='urn:oioubl:id:taxschemeid-1.1',
                            scheme_agency_id='320'
                        ),
                        name=Name(
                            value='Moms'
                        )
                    )
                ),
            ),
            party_legal_entity=(
                PartyLegalEntity(
                    registration_name=RegistrationName(
                        value='Gentofte Kommune'
                    ),
                    company_id=CompanyId(
                        value='DK12345678',
                        scheme_id='DK:CVR'
                    )
                ),
            ),
            contact=Contact(
                id=Id(
                    value='12345678'
                ),
                name=Name(
                    value='Sille Schyberg'
                )
            )
        )
    ),
    seller_supplier_party=SellerSupplierParty(
        customer_assigned_account_id=CustomerAssignedAccountId(
            value='LEV00123'
        ),
        party=Party(
            endpoint_id=EndpointId(
                value='DK18296799',
                scheme_id='DK:CVR'
            ),
            party_identification=(
                PartyIdentification(
                    id=Id(
                        value='DK18296799',
                        scheme_id='DK:CVR'
                    )
                ),
            ),
            party_name=(
                PartyName(
                    name=Name(
                        value='Delcomputer A/S'
                    )
                ),
            ),
            postal_address=PostalAddress(
                address_format_code=AddressFormatCode(
                    value='StructuredDK',
                    list_id='urn:oioubl:codelist:addressformatcode-1.1',
                    list_agency_id='320'
                ),
                street_name=(
                    StreetName(
                        value='Arne Jacobsens Allé'
                    ),
                ),
                building_number=BuildingNumber(
                    value='15'
                ),
                city_name=(
                    CityName(
                        value='København S'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='2300'
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            ),
            party_tax_scheme=(
                PartyTaxScheme(
                    company_id=CompanyId(
                        value='DK18296799',
                        scheme_id='DK:SE'
                    ),
                    tax_scheme=TaxScheme(
                        id=Id(
                            value='63',
                            scheme_id='urn:oioubl:id:taxschemeid-1.1',
                            scheme_agency_id='320'
                        ),
                        name=Name(
                            value='Moms'
                        )
                    )
                ),
            ),
            party_legal_entity=(
                PartyLegalEntity(
                    registration_name=RegistrationName(
                        value='Delcomputer A/S'
                    ),
                    company_id=CompanyId(
                        value='DK18296799',
                        scheme_id='DK:CVR'
                    )
                ),
            )
        )
    ),
    delivery=(
        Delivery(
            delivery_address=DeliveryAddress(
                address_format_code=AddressFormatCode(
                    value='StructuredDK',
                    list_id='urn:oioubl:codelist:addressformatcode-1.1',
                    list_agency_id='320'
                ),
                street_name=(
                    StreetName(
                        value='Bernstorffsvej'
                    ),
                ),
                building_number=BuildingNumber(
                    value='161'
                ),
                city_name=(
                    CityName(
                        value='Charlottenlund'
                    ),
                ),
                postal_zone=(
                    PostalZone(
                        value='2920'
                    ),
                ),
                address_line=(
                    AddressLine(
                        line=(
                            Line(
                                value='1. sal'
                            ),
                        )
                    ),
                    AddressLine(
                        line=(
                            Line(
                                value='IT-afdelingen'
                            ),
                        )
                    ),
                ),
                country=Country(
                    identification_code=IdentificationCode(
                        value='DK'
                    )
                )
            ),
            requested_delivery_period=RequestedDeliveryPeriod(
                start_date=StartDate(
                    value=XmlDate(2008, 5, 6)
                ),
                start_time=StartTime(
                    value=XmlTime(9, 30, 47, 0, 0)
                ),
                end_date=EndDate(
                    value=XmlDate(2008, 5, 10)
                ),
                end_time=EndTime(
                    value=XmlTime(9, 30, 47, 0, 0)
                )
            )
        ),
    ),
    delivery_terms=(
        DeliveryTerms(
            special_terms=(
                SpecialTerms(
                    value='1% reduktion i kontraktsummen pr. dags forsinkelse jf. SKI kontrakt'
                ),
            )
        ),
    ),
    contract=(
        Contract(
            contract_document_reference=(
                ContractDocumentReference(
                    id=Id(
                        value='SKI123456'
                    ),
                    issue_date=IssueDate(
                        value=XmlDate(2006, 1, 1)
                    )
                ),
            )
        ),
    ),
    request_for_quotation_line=(
        RequestForQuotationLine(
            id=Id(
                value='1'
            ),
            note=(
                Note(
                    value='Computer'
                ),
            ),
            line_item=LineItem(
                id=Id(
                    value='DELL1052665'
                ),
                quantity=Quantity(
                    value=Decimal(35),
                    unit_code='NIU'
                ),
                item=Item(
                    description=(
                        Description(
                            value='Stationær computer'
                        ),
                    ),
                    name=(
                        Name(
                            value='Dell PrecisionTM  T3400'
                        ),
                    )
                )
            )
        ),
        RequestForQuotationLine(
            id=Id(
                value='2'
            ),
            note=(
                Note(
                    value='Skærm'
                ),
            ),
            line_item=LineItem(
                id=Id(
                    value='DELL2363463'
                ),
                quantity=Quantity(
                    value=Decimal(35),
                    unit_code='NIU'
                ),
                item=Item(
                    description=(
                        Description(
                            value='Fladskærm'
                        ),
                    ),
                    name=(
                        Name(
                            value='FP/BL 1908WFP'
                        ),
                    )
                )
            )
        ),
        RequestForQuotationLine(
            id=Id(
                value='3'
            ),
            note=(
                Note(
                    value='Mus'
                ),
            ),
            line_item=LineItem(
                id=Id(
                    value='DELL2367452'
                ),
                quantity=Quantity(
                    value=Decimal(35),
                    unit_code='NIU'
                ),
                item=Item(
                    description=(
                        Description(
                            value='Mus'
                        ),
                    ),
                    name=(
                        Name(
                            value='Dell Quietkey USB-tastatur, sort - Dansk (QWERTY)'
                        ),
                    )
                )
            )
        ),
        RequestForQuotationLine(
            id=Id(
                value='4'
            ),
            note=(
                Note(
                    value='Tastatur'
                ),
            ),
            line_item=LineItem(
                id=Id(
                    value='DELL8436783'
                ),
                quantity=Quantity(
                    value=Decimal(35),
                    unit_code='NIU'
                ),
                item=Item(
                    description=(
                        Description(
                            value='Tastatur'
                        ),
                    ),
                    name=(
                        Name(
                            value='Dell Quietkey USB-tastatur, sort - Dansk (QWERTY)'
                        ),
                    )
                )
            )
        ),
    )
)
