from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_cxn import CtCxn
from ooxml.models.ct_cxn_list import CtCxnList
from ooxml.models.ct_direction import CtDirection
from ooxml.models.ct_elem_prop_set import CtElemPropSet
from ooxml.models.ct_layout_variable_property_set import CtLayoutVariablePropertySet
from ooxml.models.ct_office_art_extension import CtOfficeArtExtension
from ooxml.models.ct_office_art_extension_list import CtOfficeArtExtensionList
from ooxml.models.ct_pt import CtPt
from ooxml.models.ct_pt_list import CtPtList
from ooxml.models.ct_regular_text_run import CtRegularTextRun
from ooxml.models.ct_resize_handles import CtResizeHandles
from ooxml.models.ct_shape_properties import CtShapeProperties
from ooxml.models.ct_text_body import CtTextBody
from ooxml.models.ct_text_body_properties import CtTextBodyProperties
from ooxml.models.ct_text_character_properties import CtTextCharacterProperties
from ooxml.models.ct_text_list_style import CtTextListStyle
from ooxml.models.ct_text_paragraph import CtTextParagraph
from ooxml.models.ct_whole_e2o_formatting import CtWholeE2OFormatting
from ooxml.models.data_model import DataModel
from ooxml.models.st_cxn_type import StCxnType
from ooxml.models.st_pt_type import StPtType
from ooxml.models.st_resize_handles_str import StResizeHandlesStr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = DataModel(
    pt_lst=CtPtList(
        pt=[
            CtPt(
                pr_set=CtElemPropSet(
                    lo_type_id='urn:microsoft.com/office/officeart/2005/8/layout/default',
                    lo_cat_id='list',
                    qs_type_id='urn:microsoft.com/office/officeart/2005/8/quickstyle/simple1',
                    qs_cat_id='simple',
                    cs_type_id='urn:microsoft.com/office/officeart/2005/8/colors/accent1_2',
                    cs_cat_id='accent1',
                    phldr=True
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                type_value=StPtType.DOC
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]'
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US'
                                    ),
                                    t='Hello'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{D5DF5935-DA8A-4E2B-BDE2-C70E454C338C}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{2F38AA7D-8133-4B72-AD57-1B56D851C197}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{E11FA62B-0851-4209-ADF0-4AF31390AA62}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{51FAB0CB-0573-4183-B9D1-B5098E89212F}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{E11FA62B-0851-4209-ADF0-4AF31390AA62}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]'
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US'
                                    ),
                                    t='Goodbye'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{20AFF861-B1C5-493A-8E0C-899AB5AB1909}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{7D54FA79-4639-481E-9C68-E0B4CFCCA028}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{ED1ECBD3-4897-46F8-AC1A-CFB86FD251D4}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{5683F8AD-85A4-4AD5-9873-D2085C3A8CAA}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{ED1ECBD3-4897-46F8-AC1A-CFB86FD251D4}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]'
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US'
                                    ),
                                    t='CU'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{75D78E8C-0423-4B40-8715-0235EA863DFC}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{CD4D7B08-90FC-4F74-B943-C645BFA3A4D9}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{B1A0BA7F-872F-495F-ADA9-3B8C3BAF1189}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{348C227E-BE44-4A35-92C0-A13E8E780F20}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{B1A0BA7F-872F-495F-ADA9-3B8C3BAF1189}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]'
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US'
                                    ),
                                    t='Test'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{4F73197E-4234-4540-A459-6F8CCA065F8D}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{6CC2EB60-B7E0-424B-B1BD-404ADB0A39CF}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{AA255019-BE89-40F7-A5AE-8D572B635F2D}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{C43299DA-7F90-47C3-B1F4-4EDF5DCD1311}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{AA255019-BE89-40F7-A5AE-8D572B635F2D}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]'
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            r_or_br_or_fld=[
                                CtRegularTextRun(
                                    r_pr=CtTextCharacterProperties(
                                        lang='en-US'
                                    ),
                                    t='More'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{9505E93D-3CD0-4867-AFE7-89DE01D021E8}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{98E9CDA4-11EC-4972-8C18-2792F7EE0815}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{8699C95D-26A3-44C6-B31B-087AD543FB83}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{B6D3A306-0CCA-4660-AFB7-BA179D1F3ED7}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{8699C95D-26A3-44C6-B31B-087AD543FB83}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        dir=CtDirection(

                        ),
                        resize_handles=CtResizeHandles(
                            val=StResizeHandlesStr.EXACT
                        )
                    ),
                    pres_assoc_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                    pres_name='diagram',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{D5DF5935-DA8A-4E2B-BDE2-C70E454C338C}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{72DCE7C3-5884-4FA3-AF9F-51A6D3D227FE}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{51FAB0CB-0573-4183-B9D1-B5098E89212F}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{3B1C7062-06D9-491E-B21A-C665E08F698A}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{20AFF861-B1C5-493A-8E0C-899AB5AB1909}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{F7A6A7D5-3FD0-43BC-867E-558FAE06B303}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{5683F8AD-85A4-4AD5-9873-D2085C3A8CAA}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{74A3786A-6422-447C-A81B-69A509FC95FA}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{75D78E8C-0423-4B40-8715-0235EA863DFC}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=2,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{8D5B8024-C26B-4C03-9269-D1BEEC75ACEB}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{348C227E-BE44-4A35-92C0-A13E8E780F20}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{2847B49F-C2C6-4676-8F97-400AA8E8DC40}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{4F73197E-4234-4540-A459-6F8CCA065F8D}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=3,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                t=CtTextBody(
                    body_pr=CtTextBodyProperties(

                    ),
                    lst_style=CtTextListStyle(

                    ),
                    p=[
                        CtTextParagraph(
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US'
                            )
                        ),
                    ]
                ),
                model_id='{52880EA1-73CF-4D92-A76B-75A79CE49642}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{C43299DA-7F90-47C3-B1F4-4EDF5DCD1311}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{B426685B-0864-4905-8C2F-99897FBCEAE5}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{9505E93D-3CD0-4867-AFE7-89DE01D021E8}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=4,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{DBC9EC45-3F69-4623-A171-BA011641142F}',
                type_value=StPtType.PRES
            ),
        ]
    ),
    cxn_lst=CtCxnList(
        cxn=[
            CtCxn(
                model_id='{B1A0BA7F-872F-495F-ADA9-3B8C3BAF1189}',
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{75D78E8C-0423-4B40-8715-0235EA863DFC}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{CD4D7B08-90FC-4F74-B943-C645BFA3A4D9}',
                sib_trans_id='{348C227E-BE44-4A35-92C0-A13E8E780F20}'
            ),
            CtCxn(
                model_id='{C8DB3670-2586-4D4E-893F-FB2637B49BFB}',
                type_value=StCxnType.PRES_OF,
                src_id='{9505E93D-3CD0-4867-AFE7-89DE01D021E8}',
                dest_id='{DBC9EC45-3F69-4623-A171-BA011641142F}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{8699C95D-26A3-44C6-B31B-087AD543FB83}',
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{9505E93D-3CD0-4867-AFE7-89DE01D021E8}',
                src_ord=4,
                dest_ord=0,
                par_trans_id='{98E9CDA4-11EC-4972-8C18-2792F7EE0815}',
                sib_trans_id='{B6D3A306-0CCA-4660-AFB7-BA179D1F3ED7}'
            ),
            CtCxn(
                model_id='{F9A852C8-8424-40E6-BDED-19EF97E8EB4B}',
                type_value=StCxnType.PRES_OF,
                src_id='{20AFF861-B1C5-493A-8E0C-899AB5AB1909}',
                dest_id='{F7A6A7D5-3FD0-43BC-867E-558FAE06B303}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{AA255019-BE89-40F7-A5AE-8D572B635F2D}',
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{4F73197E-4234-4540-A459-6F8CCA065F8D}',
                src_ord=3,
                dest_ord=0,
                par_trans_id='{6CC2EB60-B7E0-424B-B1BD-404ADB0A39CF}',
                sib_trans_id='{C43299DA-7F90-47C3-B1F4-4EDF5DCD1311}'
            ),
            CtCxn(
                model_id='{92ACFBA4-CD1B-4502-B9C7-777193F734F1}',
                type_value=StCxnType.PRES_OF,
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{ED1ECBD3-4897-46F8-AC1A-CFB86FD251D4}',
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{20AFF861-B1C5-493A-8E0C-899AB5AB1909}',
                src_ord=1,
                dest_ord=0,
                par_trans_id='{7D54FA79-4639-481E-9C68-E0B4CFCCA028}',
                sib_trans_id='{5683F8AD-85A4-4AD5-9873-D2085C3A8CAA}'
            ),
            CtCxn(
                model_id='{7170DFE7-E05A-4947-99C7-0B385B5126BD}',
                type_value=StCxnType.PRES_OF,
                src_id='{75D78E8C-0423-4B40-8715-0235EA863DFC}',
                dest_id='{8D5B8024-C26B-4C03-9269-D1BEEC75ACEB}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{E11FA62B-0851-4209-ADF0-4AF31390AA62}',
                src_id='{4CB24837-CB4D-426A-9570-C24FE05D8830}',
                dest_id='{D5DF5935-DA8A-4E2B-BDE2-C70E454C338C}',
                src_ord=0,
                dest_ord=0,
                par_trans_id='{2F38AA7D-8133-4B72-AD57-1B56D851C197}',
                sib_trans_id='{51FAB0CB-0573-4183-B9D1-B5098E89212F}'
            ),
            CtCxn(
                model_id='{3CF9B912-95B0-49F0-B809-FB27216E47CB}',
                type_value=StCxnType.PRES_OF,
                src_id='{4F73197E-4234-4540-A459-6F8CCA065F8D}',
                dest_id='{52880EA1-73CF-4D92-A76B-75A79CE49642}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{5168C9B6-A843-4C4F-8C06-CA79ED3A7EE9}',
                type_value=StCxnType.PRES_OF,
                src_id='{D5DF5935-DA8A-4E2B-BDE2-C70E454C338C}',
                dest_id='{72DCE7C3-5884-4FA3-AF9F-51A6D3D227FE}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{64ECAD35-0CAD-4800-9DE2-B80BDE5579BA}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{72DCE7C3-5884-4FA3-AF9F-51A6D3D227FE}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{1B77E586-CC79-433F-B392-EEC5D85EF021}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{3B1C7062-06D9-491E-B21A-C665E08F698A}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{12C77FF8-1721-4E9C-8286-77B01ED0C550}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{F7A6A7D5-3FD0-43BC-867E-558FAE06B303}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{6925AE10-CBF3-480E-8E46-12CB49D3EB0A}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{74A3786A-6422-447C-A81B-69A509FC95FA}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{707752E2-B17D-4AE9-80F8-C01C54714D4C}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{8D5B8024-C26B-4C03-9269-D1BEEC75ACEB}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{1C16796C-3E5D-4D00-80EB-3F28C1013411}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{2847B49F-C2C6-4676-8F97-400AA8E8DC40}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{615083E7-F8DA-406E-999F-D7CAD81A89CD}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{52880EA1-73CF-4D92-A76B-75A79CE49642}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{F14C514E-985F-46FA-B5DB-96EC5DA55875}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{B426685B-0864-4905-8C2F-99897FBCEAE5}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{5F8F5E84-FF86-4218-A3AF-4A38DB6D175F}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FB1945A0-92DB-4E60-81CA-DEE7810DE660}',
                dest_id='{DBC9EC45-3F69-4623-A171-BA011641142F}',
                src_ord=8,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
        ]
    ),
    bg=CtBackgroundFormatting(

    ),
    whole=CtWholeE2OFormatting(

    ),
    ext_lst=CtOfficeArtExtensionList(
        ext=[
            CtOfficeArtExtension(
                any_element=[
                    AnyElement(
                        qname='{http://schemas.microsoft.com/office/drawing/2008/diagram}dataModelExt',
                        text='',
                        attributes={
                            'relId': 'rId5',
                            'minVer': 'http://schemas.openxmlformats.org/drawingml/2006/diagram',
                        }
                    ),
                ],
                uri='http://schemas.microsoft.com/office/drawing/2008/diagram'
            ),
        ]
    )
)
