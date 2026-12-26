from sdmx_ml.models.constraint_attachment_type import ConstraintAttachmentType
from sdmx_ml.models.data_constraint_attachment_type import DataConstraintAttachmentType
from sdmx_ml.models.data_constraint_type import DataConstraintType
from sdmx_ml.models.data_constraints_type import DataConstraintsType
from sdmx_ml.models.data_key_set_type import DataKeySetType
from sdmx_ml.models.data_key_type import DataKeyType
from sdmx_ml.models.data_key_value_type import DataKeyValueType
from sdmx_ml.models.description import Description
from sdmx_ml.models.name import Name
from sdmx_ml.models.party_type import PartyType
from sdmx_ml.models.sender_type import SenderType
from sdmx_ml.models.simple_key_value_type import SimpleKeyValueType
from sdmx_ml.models.structure import Structure
from sdmx_ml.models.structure_header_type import StructureHeaderType
from sdmx_ml.models.structures_type import StructuresType
from xsdata.models.datatype import XmlDateTime


obj = Structure(
    header=StructureHeaderType(
        id='IREF576479',
        prepared=XmlDateTime(2024, 7, 30, 16, 40, 44, 0, 0),
        sender=SenderType(
            id='Unknown'
        ),
        receiver=(
            PartyType(
                id='not_supplied'
            ),
        )
    ),
    structures=StructuresType(
        data_constraints=DataConstraintsType(
            data_constraint=(
                DataConstraintType(
                    id='CN_SERIES_SDG_GLC',
                    urn='urn:sdmx:org.sdmx.infomodel.registry.DataConstraint=IAEG-SDGs:CN_SERIES_SDG_GLC(1.18)',
                    name=(
                        Name(
                            value='SDG Series Level content constraints sub example'
                        ),
                    ),
                    description=(
                        Description(
                            value='Sub-example of SDG Series Level content constraints for the Country Global Dataflow. They define which dimensions/codes are enabled for a set of series.'
                        ),
                    ),
                    version='1.18',
                    agency_id='IAEG-SDGs',
                    constraint_attachment=DataConstraintAttachmentType(
                        choice=(
                            ConstraintAttachmentType.Dataflow(
                                value='urn:sdmx:org.sdmx.infomodel.datastructure.Dataflow=IAEG-SDGs:DF_SDG_GLC(1.18)'
                            ),
                        )
                    ),
                    data_key_set=(
                        DataKeySetType(
                            key=(
                                DataKeyType(
                                    key_value=(
                                        DataKeyValueType(
                                            id='SERIES',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='SI_POV_DAY1'
                                                ),
                                                SimpleKeyValueType(
                                                    value='SI_POV_EMP1'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='UNIT_MEASURE',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='PT'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='UNIT_MULT',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='0'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='COMPOSITE_BREAKDOWN',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_MIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_NOMIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_EUMIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_NONEUMIGRANT'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='INCOME_WEALTH_QUANTILE',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='PRODUCT',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='ACTIVITY',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                            )
                                        ),
                                    )
                                ),
                                DataKeyType(
                                    key_value=(
                                        DataKeyValueType(
                                            id='SERIES',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='FB_BNK_ACCSS_ILF'
                                                ),
                                                SimpleKeyValueType(
                                                    value='FB_BNK_ACCSS_OLF'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='UNIT_MEASURE',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='PT'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='UNIT_MULT',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='0'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='AGE',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='Y15T24'
                                                ),
                                                SimpleKeyValueType(
                                                    value='Y_GE15'
                                                ),
                                                SimpleKeyValueType(
                                                    value='Y_GE25'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='COMPOSITE_BREAKDOWN',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_MIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_NOMIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_EUMIGRANT'
                                                ),
                                                SimpleKeyValueType(
                                                    value='MS_NONEUMIGRANT'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='PRODUCT',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                            )
                                        ),
                                        DataKeyValueType(
                                            id='ACTIVITY',
                                            value=(
                                                SimpleKeyValueType(
                                                    value='_T'
                                                ),
                                            )
                                        ),
                                    )
                                ),
                            ),
                            is_included=True
                        ),
                    )
                ),
            )
        )
    )
)
