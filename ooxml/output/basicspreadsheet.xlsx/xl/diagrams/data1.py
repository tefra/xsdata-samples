from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_cxn import CtCxn
from ooxml.models.ct_cxn_list import CtCxnList
from ooxml.models.ct_direction import CtDirection
from ooxml.models.ct_elem_prop_set import CtElemPropSet
from ooxml.models.ct_layout_variable_property_set import CtLayoutVariablePropertySet
from ooxml.models.ct_pt import CtPt
from ooxml.models.ct_pt_list import CtPtList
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


obj = DataModel(
    pt_lst=CtPtList(
        pt=[
            CtPt(
                pr_set=CtElemPropSet(
                    lo_type_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1',
                    lo_cat_id='list',
                    qs_type_id='urn:microsoft.com/office/officeart/2005/8/quickstyle/simple1#1',
                    qs_cat_id='simple',
                    cs_type_id='urn:microsoft.com/office/officeart/2005/8/colors/accent1_2',
                    cs_cat_id='accent1',
                    phldr=False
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
                model_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                type_value=StPtType.DOC
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]',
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
                model_id='{413B71F4-AA4B-4284-983E-F0BDBAF8D756}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{E189EBCC-BE12-486E-BD15-240AF9469708}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{E0E93856-80B5-4063-852E-4113B423DA2A}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{B266C80D-54EF-4EA4-8296-6A8A25656BAF}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{E0E93856-80B5-4063-852E-4113B423DA2A}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]',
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
                model_id='{E475AB8B-D3FD-4ADA-9A6F-C0CCD3C230C1}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{C113EF8A-BB8A-41CE-B29F-1FB27A05CD0B}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{81B444EA-C40D-49C9-B39C-2603E941B559}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{753CC828-72CA-4C6D-BAF1-01D78F4C1EF8}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{81B444EA-C40D-49C9-B39C-2603E941B559}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]',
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
                model_id='{C328EACF-D31D-49BD-8D56-C65671E9C055}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{F58B4E4D-DD67-432C-9589-1D41B0242544}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{F047DD66-8D54-494B-97FB-8F2D8A146E2E}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{437DB662-0A1E-433A-9A50-A2E9CDD0D8A1}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{F047DD66-8D54-494B-97FB-8F2D8A146E2E}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]',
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
                model_id='{714D4F86-D7C8-4A61-96A2-8A8BAF78C884}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FBBF3C37-2CB3-4760-AFAE-F8A85FD47465}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{3F1F9C12-C3B0-47A9-B231-A6FEC7532530}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{42FD64E4-2DB6-4E92-AFA1-170F012C2EEC}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{3F1F9C12-C3B0-47A9-B231-A6FEC7532530}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    phldr_t='[Text]',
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
                model_id='{3CDB07D6-DA20-4C9A-B0B6-B41AFCF1779D}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{38B96E76-782C-48FC-B165-175279AFEC99}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{141DBE30-ED77-470E-98ED-084CF82A1515}'
            ),
            CtPt(
                pr_set=CtElemPropSet(

                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{A70DB508-44EB-4E1F-80AB-F301ED6C89DB}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{141DBE30-ED77-470E-98ED-084CF82A1515}'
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
                    pres_assoc_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                    pres_name='Name0',
                    pres_style_cnt=0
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
                model_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{413B71F4-AA4B-4284-983E-F0BDBAF8D756}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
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
                model_id='{4C6C974E-D8F1-4AE5-9570-5ECD32F661B3}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{B266C80D-54EF-4EA4-8296-6A8A25656BAF}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{A875EBE5-E698-4AB6-B451-8CB3F3C13FCE}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{E475AB8B-D3FD-4ADA-9A6F-C0CCD3C230C1}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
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
                model_id='{5019CB9D-8142-4DE5-9986-EDB67279D57A}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{753CC828-72CA-4C6D-BAF1-01D78F4C1EF8}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{FFDD9BE3-3294-474D-8D90-3FA727734843}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{C328EACF-D31D-49BD-8D56-C65671E9C055}',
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
                model_id='{B19DE9E6-D85B-412E-B65D-B459655447FE}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{437DB662-0A1E-433A-9A50-A2E9CDD0D8A1}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{AED1E743-0F7D-4893-8092-CA920CA90EDD}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{714D4F86-D7C8-4A61-96A2-8A8BAF78C884}',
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
                model_id='{8BCE084C-E50E-4B68-A4E0-F6062F2B990D}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{42FD64E4-2DB6-4E92-AFA1-170F012C2EEC}',
                    pres_name='sibTrans',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{8767C047-5047-49CF-AF99-C386374B3019}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{3CDB07D6-DA20-4C9A-B0B6-B41AFCF1779D}',
                    pres_name='node',
                    pres_style_lbl='node1',
                    pres_style_idx=4,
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
                model_id='{0BDC1EF5-8E44-4C31-8A3F-067A96C5C830}',
                type_value=StPtType.PRES
            ),
        ]
    ),
    cxn_lst=CtCxnList(
        cxn=[
            CtCxn(
                model_id='{8B1A2A7A-547F-4CFE-92A2-C652A7CB0D6C}',
                type_value=StCxnType.PRES_OF,
                src_id='{413B71F4-AA4B-4284-983E-F0BDBAF8D756}',
                dest_id='{4C6C974E-D8F1-4AE5-9570-5ECD32F661B3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{6D3287E6-528E-49F2-9E03-BC2B030F24CD}',
                type_value=StCxnType.PRES_OF,
                src_id='{C328EACF-D31D-49BD-8D56-C65671E9C055}',
                dest_id='{B19DE9E6-D85B-412E-B65D-B459655447FE}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{E0E93856-80B5-4063-852E-4113B423DA2A}',
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{413B71F4-AA4B-4284-983E-F0BDBAF8D756}',
                src_ord=0,
                dest_ord=0,
                par_trans_id='{E189EBCC-BE12-486E-BD15-240AF9469708}',
                sib_trans_id='{B266C80D-54EF-4EA4-8296-6A8A25656BAF}'
            ),
            CtCxn(
                model_id='{3F1F9C12-C3B0-47A9-B231-A6FEC7532530}',
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{714D4F86-D7C8-4A61-96A2-8A8BAF78C884}',
                src_ord=3,
                dest_ord=0,
                par_trans_id='{FBBF3C37-2CB3-4760-AFAE-F8A85FD47465}',
                sib_trans_id='{42FD64E4-2DB6-4E92-AFA1-170F012C2EEC}'
            ),
            CtCxn(
                model_id='{06A784A0-1919-456C-9A0B-A3B182A38B5A}',
                type_value=StCxnType.PRES_OF,
                src_id='{E475AB8B-D3FD-4ADA-9A6F-C0CCD3C230C1}',
                dest_id='{5019CB9D-8142-4DE5-9986-EDB67279D57A}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{DFB09FEB-87DE-4A79-95BB-8FD1D25DDCAC}',
                type_value=StCxnType.PRES_OF,
                src_id='{3CDB07D6-DA20-4C9A-B0B6-B41AFCF1779D}',
                dest_id='{0BDC1EF5-8E44-4C31-8A3F-067A96C5C830}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{141DBE30-ED77-470E-98ED-084CF82A1515}',
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{3CDB07D6-DA20-4C9A-B0B6-B41AFCF1779D}',
                src_ord=4,
                dest_ord=0,
                par_trans_id='{38B96E76-782C-48FC-B165-175279AFEC99}',
                sib_trans_id='{A70DB508-44EB-4E1F-80AB-F301ED6C89DB}'
            ),
            CtCxn(
                model_id='{F047DD66-8D54-494B-97FB-8F2D8A146E2E}',
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{C328EACF-D31D-49BD-8D56-C65671E9C055}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{F58B4E4D-DD67-432C-9589-1D41B0242544}',
                sib_trans_id='{437DB662-0A1E-433A-9A50-A2E9CDD0D8A1}'
            ),
            CtCxn(
                model_id='{C3B49266-3FAE-44B5-BA6B-C5F29D18FD67}',
                type_value=StCxnType.PRES_OF,
                src_id='{714D4F86-D7C8-4A61-96A2-8A8BAF78C884}',
                dest_id='{8BCE084C-E50E-4B68-A4E0-F6062F2B990D}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{81B444EA-C40D-49C9-B39C-2603E941B559}',
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{E475AB8B-D3FD-4ADA-9A6F-C0CCD3C230C1}',
                src_ord=1,
                dest_ord=0,
                par_trans_id='{C113EF8A-BB8A-41CE-B29F-1FB27A05CD0B}',
                sib_trans_id='{753CC828-72CA-4C6D-BAF1-01D78F4C1EF8}'
            ),
            CtCxn(
                model_id='{04A196B1-B234-4F07-B7F3-9BDD6703E9EB}',
                type_value=StCxnType.PRES_OF,
                src_id='{7A61466D-66A2-425D-890A-22646B5566C4}',
                dest_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{0394AD4B-44D8-46B8-A584-12BF287D2D9E}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{4C6C974E-D8F1-4AE5-9570-5ECD32F661B3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{DA84C88C-1BB6-40CB-9517-E79EF6FE4D86}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{A875EBE5-E698-4AB6-B451-8CB3F3C13FCE}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{6837F2DC-12E9-4BD1-879D-DB41E44A3E1E}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{5019CB9D-8142-4DE5-9986-EDB67279D57A}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{502F6B84-2AF6-42C6-B61F-B1EB64092F3F}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{FFDD9BE3-3294-474D-8D90-3FA727734843}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{569887B5-EB34-451F-9F7C-B709129B180D}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{B19DE9E6-D85B-412E-B65D-B459655447FE}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{B1698427-E8E7-4C29-A5E1-A355773652C3}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{AED1E743-0F7D-4893-8092-CA920CA90EDD}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{6F41FFFF-8C3C-421C-B8CD-3D407A9929C7}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{8BCE084C-E50E-4B68-A4E0-F6062F2B990D}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{31B3A5FE-4138-4CF1-A3B3-B2D8858F2646}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{8767C047-5047-49CF-AF99-C386374B3019}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
            CtCxn(
                model_id='{CBDCF79C-658E-4568-A1AD-E0A8EC3FD879}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{D53A2185-E3E6-4FFD-BFBF-36134020761D}',
                dest_id='{0BDC1EF5-8E44-4C31-8A3F-067A96C5C830}',
                src_ord=8,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/default#1'
            ),
        ]
    ),
    bg=CtBackgroundFormatting(

    ),
    whole=CtWholeE2OFormatting(

    )
)
