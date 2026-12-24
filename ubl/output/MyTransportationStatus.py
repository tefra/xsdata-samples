from ubl.models.common.ubl_common_aggregate_components_2_5 import Consignment
from ubl.models.common.ubl_common_aggregate_components_2_5 import Contact
from ubl.models.common.ubl_common_aggregate_components_2_5 import CurrentStatus
from ubl.models.common.ubl_common_aggregate_components_2_5 import TransportEvent
from ubl.models.common.ubl_common_basic_components_2_5 import ConditionCode
from ubl.models.common.ubl_common_basic_components_2_5 import CustomizationId
from ubl.models.common.ubl_common_basic_components_2_5 import Description
from ubl.models.common.ubl_common_basic_components_2_5 import ElectronicMail
from ubl.models.common.ubl_common_basic_components_2_5 import Id
from ubl.models.common.ubl_common_basic_components_2_5 import IssueDate
from ubl.models.common.ubl_common_basic_components_2_5 import IssueTime
from ubl.models.common.ubl_common_basic_components_2_5 import Name
from ubl.models.common.ubl_common_basic_components_2_5 import ProfileId
from ubl.models.common.ubl_common_basic_components_2_5 import SummaryDescription
from ubl.models.common.ubl_common_basic_components_2_5 import UblversionId
from ubl.models.common.ubl_common_extension_components_2_5 import ExtensionContent
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextension
from ubl.models.common.ubl_common_extension_components_2_5 import Ublextensions
from ubl.models.maindoc.ubl_transportation_status_2_5 import TransportationStatus
from xsdata.formats.dataclass.models.generics import AnyElement
from xsdata.models.datatype import XmlDate
from xsdata.models.datatype import XmlTime


obj = TransportationStatus(
    ublextensions=Ublextensions(
        ublextension=(
            Ublextension(
                extension_content=ExtensionContent(
                    other_element=AnyElement(
                        qname='{urn:X-MyCompany:Extension}Additional',
                        text='',
                        children=[
                            AnyElement(
                                qname='{urn:X-MyCompany:Aggregate}QualificationLevel',
                                text='',
                                children=[
                                    AnyElement(
                                        qname='{urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2}ID',
                                        text='L1'
                                    ),
                                    AnyElement(
                                        qname='{urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2}Description',
                                        text='Level 1'
                                    ),
                                    AnyElement(
                                        qname='{urn:X-MyCompany:Basic}LevelPrerequisite',
                                        text='Level0'
                                    ),
                                ]
                            ),
                            AnyElement(
                                qname='{urn:X-MyCompany:Aggregate}ThirdPartyBilling',
                                text='',
                                children=[
                                    AnyElement(
                                        qname='{urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2}Party',
                                        text='',
                                        children=[
                                            AnyElement(
                                                qname='{urn:oasis:names:specification:ubl:schema:xsd:CommonAggregateComponents-2}PartyName',
                                                text='',
                                                children=[
                                                    AnyElement(
                                                        qname='{urn:oasis:names:specification:ubl:schema:xsd:CommonBasicComponents-2}Name',
                                                        text='Jane Doe'
                                                    ),
                                                ]
                                            ),
                                        ]
                                    ),
                                ]
                            ),
                        ]
                    )
                )
            ),
        )
    ),
    ublversion_id=UblversionId(
        value='2.1'
    ),
    customization_id=CustomizationId(
        value='urn:X-demo:TransportShipments'
    ),
    profile_id=ProfileId(
        value='urn:X-demo:CoreElement'
    ),
    id=Id(
        value='1234'
    ),
    issue_date=IssueDate(
        value=XmlDate(2010, 8, 13)
    ),
    issue_time=IssueTime(
        value=XmlTime(15, 30, 0, 0, 0)
    ),
    description=(
        Description(
            value='En route'
        ),
    ),
    consignment=(
        Consignment(
            id=Id(
                value='XYZ987'
            ),
            summary_description=(
                SummaryDescription(
                    value='Electronic components'
                ),
            )
        ),
    ),
    transport_event=(
        TransportEvent(
            current_status=(
                CurrentStatus(
                    condition_code=ConditionCode(
                        value='31'
                    ),
                    description=(
                        Description(
                            value='En route'
                        ),
                    )
                ),
            ),
            contact=(
                Contact(
                    name=Name(
                        value='John Smith'
                    ),
                    electronic_mail=ElectronicMail(
                        value='jsmith@example.com'
                    )
                ),
            )
        ),
    )
)
