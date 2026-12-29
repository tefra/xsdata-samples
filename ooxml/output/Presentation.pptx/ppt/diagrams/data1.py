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
                model_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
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
                                        lang='en-US',
                                        dirty=False,
                                        smt_clean=False
                                    ),
                                    t='1'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                dirty=False
                            )
                        ),
                    ]
                ),
                model_id='{91C4CD66-7C94-4A3A-8C3D-B55CFF0ECFA6}'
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
                model_id='{97EE445F-584F-4F62-B824-9E58671DA625}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{1F7FEF25-8608-4206-8933-40D9D930B237}'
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
                model_id='{D1FA2C9A-C883-4908-9F23-E256A8652223}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{1F7FEF25-8608-4206-8933-40D9D930B237}'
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
                                        lang='en-US',
                                        dirty=False,
                                        smt_clean=False
                                    ),
                                    t='2'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                dirty=False
                            )
                        ),
                    ]
                ),
                model_id='{4538C36A-4292-4C5A-949F-FE6A545B7F3E}'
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
                model_id='{5D11BFEA-69A4-40E6-958C-F07BD60028ED}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{51A76B31-BD88-497C-ADB0-3F1B2852A229}'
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
                model_id='{F2D98DC7-C852-4CBE-997D-F85C4880A267}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{51A76B31-BD88-497C-ADB0-3F1B2852A229}'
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
                                        lang='en-US',
                                        dirty=False,
                                        smt_clean=False
                                    ),
                                    t='3'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                dirty=False
                            )
                        ),
                    ]
                ),
                model_id='{EB88AED6-741D-47FF-B688-CCEF89B6E3A6}'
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
                model_id='{576FFAFD-8CD9-4A8A-B8E8-6B4BB0E97F26}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{1EEF01A5-8920-4257-862A-A60A396B5797}'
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
                model_id='{CCC8D747-3D9E-47EF-888D-E98A7E68861F}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{1EEF01A5-8920-4257-862A-A60A396B5797}'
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
                                        lang='en-US',
                                        dirty=False,
                                        smt_clean=False
                                    ),
                                    t='4'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                dirty=False
                            )
                        ),
                    ]
                ),
                model_id='{68883119-04FB-4C10-BEC4-F90BD0DA412B}'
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
                model_id='{B71669CD-A08B-4B2C-A883-24BC93C5F26A}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{965B9C85-5DFE-47A4-A532-F5F6EA43802F}'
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
                model_id='{86213E24-36C7-4284-AE83-845E83BE4D7C}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{965B9C85-5DFE-47A4-A532-F5F6EA43802F}'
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
                                        lang='en-US',
                                        dirty=False,
                                        smt_clean=False
                                    ),
                                    t='5'
                                ),
                            ],
                            end_para_rpr=CtTextCharacterProperties(
                                lang='en-US',
                                dirty=False
                            )
                        ),
                    ]
                ),
                model_id='{6F3098B3-04D8-420A-BF66-DEF8110F9BCC}'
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
                model_id='{D78B30A6-FDA4-4765-AEB6-ADC4EF69AC81}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{11D7BAA1-055E-43D6-9859-BEFDCCB85358}'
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
                model_id='{68CF3529-454F-4974-9EB8-21440B6E5E9B}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{11D7BAA1-055E-43D6-9859-BEFDCCB85358}'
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
                    pres_assoc_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                    pres_name='diagram',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{91C4CD66-7C94-4A3A-8C3D-B55CFF0ECFA6}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FCABB747-DEDA-4126-BFA9-B1C308EA6F0D}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{D1FA2C9A-C883-4908-9F23-E256A8652223}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FA5F382A-871F-41A4-A347-893BD22E0641}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{4538C36A-4292-4C5A-949F-FE6A545B7F3E}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{2F5D08EA-3005-4908-83E3-B556819F7DD0}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{F2D98DC7-C852-4CBE-997D-F85C4880A267}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{6DB3E073-B439-4675-8D1D-DF8FD9CE24D1}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{EB88AED6-741D-47FF-B688-CCEF89B6E3A6}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=2,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{5004FBD9-C4EF-4E0F-A89B-CD45B8C3A094}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{CCC8D747-3D9E-47EF-888D-E98A7E68861F}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{CBCF0F32-A2B4-4AB8-85A2-343F617423AC}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{68883119-04FB-4C10-BEC4-F90BD0DA412B}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=3,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{1CDFF20C-444F-4F96-85C7-4FBDCAEC3FE3}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{86213E24-36C7-4284-AE83-845E83BE4D7C}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{889C1134-958B-428F-906F-852609F93B08}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{6F3098B3-04D8-420A-BF66-DEF8110F9BCC}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=4,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{E2833A5A-CBC4-41E0-B854-7BA4B3BD0E10}',
                type_value=StPtType.PRES
            ),
        ]
    ),
    cxn_lst=CtCxnList(
        cxn=[
            CtCxn(
                model_id='{51A76B31-BD88-497C-ADB0-3F1B2852A229}',
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{4538C36A-4292-4C5A-949F-FE6A545B7F3E}',
                src_ord=1,
                dest_ord=0,
                par_trans_id='{5D11BFEA-69A4-40E6-958C-F07BD60028ED}',
                sib_trans_id='{F2D98DC7-C852-4CBE-997D-F85C4880A267}'
            ),
            CtCxn(
                model_id='{2127BFC2-D8EC-4A79-A22B-37793C90A4A8}',
                type_value=StCxnType.PRES_OF,
                src_id='{4538C36A-4292-4C5A-949F-FE6A545B7F3E}',
                dest_id='{2F5D08EA-3005-4908-83E3-B556819F7DD0}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{86D65199-89FC-4912-A39A-4A010021CBAE}',
                type_value=StCxnType.PRES_OF,
                src_id='{6F3098B3-04D8-420A-BF66-DEF8110F9BCC}',
                dest_id='{E2833A5A-CBC4-41E0-B854-7BA4B3BD0E10}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{1EEF01A5-8920-4257-862A-A60A396B5797}',
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{EB88AED6-741D-47FF-B688-CCEF89B6E3A6}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{576FFAFD-8CD9-4A8A-B8E8-6B4BB0E97F26}',
                sib_trans_id='{CCC8D747-3D9E-47EF-888D-E98A7E68861F}'
            ),
            CtCxn(
                model_id='{B9028D41-047B-44AB-A03B-2842A77FAADC}',
                type_value=StCxnType.PRES_OF,
                src_id='{91C4CD66-7C94-4A3A-8C3D-B55CFF0ECFA6}',
                dest_id='{FCABB747-DEDA-4126-BFA9-B1C308EA6F0D}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{250C46C1-ABDD-41F1-B820-9052D37139AB}',
                type_value=StCxnType.PRES_OF,
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{11D7BAA1-055E-43D6-9859-BEFDCCB85358}',
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{6F3098B3-04D8-420A-BF66-DEF8110F9BCC}',
                src_ord=4,
                dest_ord=0,
                par_trans_id='{D78B30A6-FDA4-4765-AEB6-ADC4EF69AC81}',
                sib_trans_id='{68CF3529-454F-4974-9EB8-21440B6E5E9B}'
            ),
            CtCxn(
                model_id='{965B9C85-5DFE-47A4-A532-F5F6EA43802F}',
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{68883119-04FB-4C10-BEC4-F90BD0DA412B}',
                src_ord=3,
                dest_ord=0,
                par_trans_id='{B71669CD-A08B-4B2C-A883-24BC93C5F26A}',
                sib_trans_id='{86213E24-36C7-4284-AE83-845E83BE4D7C}'
            ),
            CtCxn(
                model_id='{0939656D-A551-4511-B859-F702F1C68DF5}',
                type_value=StCxnType.PRES_OF,
                src_id='{68883119-04FB-4C10-BEC4-F90BD0DA412B}',
                dest_id='{1CDFF20C-444F-4F96-85C7-4FBDCAEC3FE3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{9DEE58BD-BB70-46A3-A94C-FC7E993BEEBA}',
                type_value=StCxnType.PRES_OF,
                src_id='{EB88AED6-741D-47FF-B688-CCEF89B6E3A6}',
                dest_id='{5004FBD9-C4EF-4E0F-A89B-CD45B8C3A094}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{1F7FEF25-8608-4206-8933-40D9D930B237}',
                src_id='{97A08982-DB91-46A6-90D8-7CBB2DFA85DF}',
                dest_id='{91C4CD66-7C94-4A3A-8C3D-B55CFF0ECFA6}',
                src_ord=0,
                dest_ord=0,
                par_trans_id='{97EE445F-584F-4F62-B824-9E58671DA625}',
                sib_trans_id='{D1FA2C9A-C883-4908-9F23-E256A8652223}'
            ),
            CtCxn(
                model_id='{30947921-6576-41E6-8C54-27C0EF48A731}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{FCABB747-DEDA-4126-BFA9-B1C308EA6F0D}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{665BA654-324A-40EE-9A06-1F73D0E7F488}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{FA5F382A-871F-41A4-A347-893BD22E0641}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{E509A3CF-074C-47E0-B32B-5BE2F26428CF}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{2F5D08EA-3005-4908-83E3-B556819F7DD0}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{E5ECF5F9-28A1-46C5-82C5-1EA228FF2C3B}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{6DB3E073-B439-4675-8D1D-DF8FD9CE24D1}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{49E4DDEC-DADD-4803-A63F-DABD8AA6F063}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{5004FBD9-C4EF-4E0F-A89B-CD45B8C3A094}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{83F866D1-3AB0-4776-BB0D-2D27AE8EB734}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{CBCF0F32-A2B4-4AB8-85A2-343F617423AC}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{A9E462CC-AD7B-4043-BB86-C596D54ACC2F}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{1CDFF20C-444F-4F96-85C7-4FBDCAEC3FE3}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{5CF6830C-AE07-4E9D-8B1F-1A8811153B5D}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{889C1134-958B-428F-906F-852609F93B08}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{089F140B-4DAB-48D8-83B4-88F2A828B247}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{FDA8E75E-5BC8-4FA5-8FC5-4293F8670162}',
                dest_id='{E2833A5A-CBC4-41E0-B854-7BA4B3BD0E10}',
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
                            'relId': 'rId7',
                            'minVer': 'http://schemas.openxmlformats.org/drawingml/2006/diagram',
                        }
                    ),
                ],
                uri='http://schemas.microsoft.com/office/drawing/2008/diagram'
            ),
        ]
    )
)
