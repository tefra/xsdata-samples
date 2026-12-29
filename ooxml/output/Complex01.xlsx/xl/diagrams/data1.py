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
                model_id='{76276689-9900-42A4-A97D-05C094E9F959}',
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
                                    t='aaa'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{24A56972-A9C2-4839-AA8F-5B6BFC85A347}'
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
                model_id='{73900160-B91A-4A09-B72D-828900B9ADBE}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{630264D5-870C-4FBD-A19B-4435858E7932}'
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
                model_id='{5151A5B8-05A2-4B76-8432-CE8F03D77B23}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{630264D5-870C-4FBD-A19B-4435858E7932}'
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
                                    t='bbb'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{AEE67C22-2EC3-42B5-B77D-F6AAD29ECA58}'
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
                model_id='{0313F5DA-872C-4335-AC72-CDB146044DA3}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{A39C2535-B3E1-45CB-89C6-442BE8E5C6FA}'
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
                model_id='{6C18367E-FE2E-4ABA-BA1C-0EF67AA08FB2}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{A39C2535-B3E1-45CB-89C6-442BE8E5C6FA}'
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
                                    t='ccc'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{51989711-6971-484B-8F00-0EDFAF5CF595}'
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
                model_id='{A10673CB-995A-4DF1-84C3-C36E248DF4C5}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{84A5AE2E-4F93-4316-82FB-5409D1887BC9}'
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
                model_id='{3224F8ED-552E-4AB6-B17E-C86DD70DF1AE}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{84A5AE2E-4F93-4316-82FB-5409D1887BC9}'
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
                                    t='ddd'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{0C2711C0-DA30-4AF1-A0EF-D7150EE0C6D2}'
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
                model_id='{CD16F249-3124-489E-9272-845A4AB97747}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{F8E7D8CA-5798-4D0F-95D3-2328DC70D76A}'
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
                model_id='{093079ED-8DDC-4757-88A2-73185BE415ED}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{F8E7D8CA-5798-4D0F-95D3-2328DC70D76A}'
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
                                    t='eee'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{059BF96D-A4B1-47E0-87F5-0DF76D31608F}'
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
                model_id='{1D7C5792-DE6D-408D-9762-1ADCE028AF45}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{546C2A0F-E51B-41AE-A9F1-D980CEEB6CF8}'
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
                model_id='{2895CC02-3413-4741-AED1-284981706D82}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{546C2A0F-E51B-41AE-A9F1-D980CEEB6CF8}'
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
                    pres_assoc_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                    pres_name='diagram',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{24A56972-A9C2-4839-AA8F-5B6BFC85A347}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{B9B6AF63-CBEE-495A-9B14-DABB8AC30D78}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{5151A5B8-05A2-4B76-8432-CE8F03D77B23}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{42680A7F-4A8B-4E70-8AFB-AD2745B006E5}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{AEE67C22-2EC3-42B5-B77D-F6AAD29ECA58}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{74F2756F-474D-46D1-9293-5E8A451D94BC}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{6C18367E-FE2E-4ABA-BA1C-0EF67AA08FB2}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{82B33301-6F4B-4372-9CA8-27A4D1954ECC}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{51989711-6971-484B-8F00-0EDFAF5CF595}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=2,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{0E25295C-9B60-450E-BEE9-54F1BADAE0D5}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{3224F8ED-552E-4AB6-B17E-C86DD70DF1AE}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{81348272-3E3E-44C9-A0E3-2A26CD79A21A}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{0C2711C0-DA30-4AF1-A0EF-D7150EE0C6D2}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=3,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{216E7A5E-38CD-46ED-97BD-9B59E6A10E61}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{093079ED-8DDC-4757-88A2-73185BE415ED}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{309C9358-B0AC-4D13-BBC3-A4613A1E66EA}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{059BF96D-A4B1-47E0-87F5-0DF76D31608F}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=4,
                    pres_style_cnt=5
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{06938A85-ABE7-4259-8535-52632AD9121B}',
                type_value=StPtType.PRES
            ),
        ]
    ),
    cxn_lst=CtCxnList(
        cxn=[
            CtCxn(
                model_id='{630264D5-870C-4FBD-A19B-4435858E7932}',
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{24A56972-A9C2-4839-AA8F-5B6BFC85A347}',
                src_ord=0,
                dest_ord=0,
                par_trans_id='{73900160-B91A-4A09-B72D-828900B9ADBE}',
                sib_trans_id='{5151A5B8-05A2-4B76-8432-CE8F03D77B23}'
            ),
            CtCxn(
                model_id='{DDA37086-27D4-4E94-8E74-5DFDE689E59E}',
                type_value=StCxnType.PRES_OF,
                src_id='{24A56972-A9C2-4839-AA8F-5B6BFC85A347}',
                dest_id='{B9B6AF63-CBEE-495A-9B14-DABB8AC30D78}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{546C2A0F-E51B-41AE-A9F1-D980CEEB6CF8}',
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{059BF96D-A4B1-47E0-87F5-0DF76D31608F}',
                src_ord=4,
                dest_ord=0,
                par_trans_id='{1D7C5792-DE6D-408D-9762-1ADCE028AF45}',
                sib_trans_id='{2895CC02-3413-4741-AED1-284981706D82}'
            ),
            CtCxn(
                model_id='{A39C2535-B3E1-45CB-89C6-442BE8E5C6FA}',
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{AEE67C22-2EC3-42B5-B77D-F6AAD29ECA58}',
                src_ord=1,
                dest_ord=0,
                par_trans_id='{0313F5DA-872C-4335-AC72-CDB146044DA3}',
                sib_trans_id='{6C18367E-FE2E-4ABA-BA1C-0EF67AA08FB2}'
            ),
            CtCxn(
                model_id='{7F65C362-EC51-4ED8-9998-AF15232E7787}',
                type_value=StCxnType.PRES_OF,
                src_id='{AEE67C22-2EC3-42B5-B77D-F6AAD29ECA58}',
                dest_id='{74F2756F-474D-46D1-9293-5E8A451D94BC}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{2AB0C361-FF8B-4C4C-BC68-0AEDA6A5EC71}',
                type_value=StCxnType.PRES_OF,
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{F506F795-2140-42BF-9F90-8EE28673E84A}',
                type_value=StCxnType.PRES_OF,
                src_id='{51989711-6971-484B-8F00-0EDFAF5CF595}',
                dest_id='{0E25295C-9B60-450E-BEE9-54F1BADAE0D5}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{F6BDDE80-08E0-4C46-AEF2-40E7971FB968}',
                type_value=StCxnType.PRES_OF,
                src_id='{059BF96D-A4B1-47E0-87F5-0DF76D31608F}',
                dest_id='{06938A85-ABE7-4259-8535-52632AD9121B}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{37D51693-1E05-415E-918A-C7F45D25552C}',
                type_value=StCxnType.PRES_OF,
                src_id='{0C2711C0-DA30-4AF1-A0EF-D7150EE0C6D2}',
                dest_id='{216E7A5E-38CD-46ED-97BD-9B59E6A10E61}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{84A5AE2E-4F93-4316-82FB-5409D1887BC9}',
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{51989711-6971-484B-8F00-0EDFAF5CF595}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{A10673CB-995A-4DF1-84C3-C36E248DF4C5}',
                sib_trans_id='{3224F8ED-552E-4AB6-B17E-C86DD70DF1AE}'
            ),
            CtCxn(
                model_id='{F8E7D8CA-5798-4D0F-95D3-2328DC70D76A}',
                src_id='{76276689-9900-42A4-A97D-05C094E9F959}',
                dest_id='{0C2711C0-DA30-4AF1-A0EF-D7150EE0C6D2}',
                src_ord=3,
                dest_ord=0,
                par_trans_id='{CD16F249-3124-489E-9272-845A4AB97747}',
                sib_trans_id='{093079ED-8DDC-4757-88A2-73185BE415ED}'
            ),
            CtCxn(
                model_id='{4A74D137-753B-4BBB-A732-C5BFBBD7D035}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{B9B6AF63-CBEE-495A-9B14-DABB8AC30D78}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{DEAF4355-9B79-4AEA-A280-E81F6294558C}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{42680A7F-4A8B-4E70-8AFB-AD2745B006E5}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{D9D379F1-4060-4AE5-838F-6305923C14D8}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{74F2756F-474D-46D1-9293-5E8A451D94BC}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{3EACF65C-AE35-47EC-A243-3D5C2704388F}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{82B33301-6F4B-4372-9CA8-27A4D1954ECC}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{46D1E78A-99B9-44CD-A6C1-E2EED8A211E4}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{0E25295C-9B60-450E-BEE9-54F1BADAE0D5}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{2D258B7B-D720-4CF7-9BFC-68E3AF3B7D8E}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{81348272-3E3E-44C9-A0E3-2A26CD79A21A}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{B86736BF-D450-427C-AA98-4C389307DF54}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{216E7A5E-38CD-46ED-97BD-9B59E6A10E61}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{E3F09948-09B3-4482-A860-C7AB91C6D439}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{309C9358-B0AC-4D13-BBC3-A4613A1E66EA}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default'
            ),
            CtCxn(
                model_id='{DF0B24A1-55B3-4A87-BB6C-9AD00EDC4A36}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{01CC94B2-8F5E-44C3-AA4D-D3B80D755733}',
                dest_id='{06938A85-ABE7-4259-8535-52632AD9121B}',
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
