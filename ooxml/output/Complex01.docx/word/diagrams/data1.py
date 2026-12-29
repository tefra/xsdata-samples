from ooxml.models.ct_anim_lvl import CtAnimLvl
from ooxml.models.ct_background_formatting import CtBackgroundFormatting
from ooxml.models.ct_bullet_enabled import CtBulletEnabled
from ooxml.models.ct_child_max import CtChildMax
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
from ooxml.models.st_anim_lvl_str import StAnimLvlStr
from ooxml.models.st_cxn_type import StCxnType
from ooxml.models.st_pt_type import StPtType
from ooxml.models.st_resize_handles_str import StResizeHandlesStr
from xsdata.formats.dataclass.models.generics import AnyElement


obj = DataModel(
    pt_lst=CtPtList(
        pt=[
            CtPt(
                pr_set=CtElemPropSet(
                    lo_type_id='urn:microsoft.com/office/officeart/2005/8/layout/list1',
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
                model_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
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
                                    t='Item 1'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}'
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
                model_id='{B8A7512B-6B55-401D-917F-ED48EA840000}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{0D540088-96BB-4126-8FD0-C20FC4B05131}'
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
                model_id='{ACF89A07-B067-459D-8648-8DC6675E2C24}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{0D540088-96BB-4126-8FD0-C20FC4B05131}'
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
                                    t='Item 2'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}'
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
                model_id='{803F5A71-6A7C-46F2-BDB0-5E8AD6371437}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{EC877EB0-AB4C-4510-8AA5-E9E7AE9477DE}'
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
                model_id='{FF7E39A4-2AE3-462D-8EB9-601EBFDD3943}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{EC877EB0-AB4C-4510-8AA5-E9E7AE9477DE}'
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
                                    t='Item 3'
                                ),
                            ]
                        ),
                    ]
                ),
                model_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}'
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
                model_id='{6E783AAD-C7CB-495F-A819-B60A42732337}',
                type_value=StPtType.PAR_TRANS,
                cxn_id='{6A69AF1C-E2A2-468D-9616-496EA7F68C32}'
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
                model_id='{1858B730-3CAF-456D-9D67-8FE7D37DD423}',
                type_value=StPtType.SIB_TRANS,
                cxn_id='{6A69AF1C-E2A2-468D-9616-496EA7F68C32}'
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        dir=CtDirection(

                        ),
                        anim_lvl=CtAnimLvl(
                            val=StAnimLvlStr.LVL
                        ),
                        resize_handles=CtResizeHandles(
                            val=StResizeHandlesStr.EXACT
                        )
                    ),
                    pres_assoc_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                    pres_name='linear',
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
                model_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                    pres_name='parentLin',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                    pres_name='parentLeftMargin',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=3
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
                model_id='{ABBFFC1D-C209-428E-A439-F29E8BD3626E}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        ch_max=CtChildMax(
                            val=0
                        ),
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                    pres_name='parentText',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=3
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
                model_id='{BEDA8E25-BDC8-4169-BB3F-A5089091E57E}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                    pres_name='negativeSpace',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{C1196124-FB41-4127-ACA1-E937855C994F}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                    pres_name='childText',
                    pres_style_lbl='conFgAcc1',
                    pres_style_idx=0,
                    pres_style_cnt=3
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{E69C432B-90BC-4ABD-87CA-31144D9DEE3F}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{ACF89A07-B067-459D-8648-8DC6675E2C24}',
                    pres_name='spaceBetweenRectangles',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{5B4D6D5B-FD54-40B7-B57D-5D5EF43F9E49}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                    pres_name='parentLin',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                    pres_name='parentLeftMargin',
                    pres_style_lbl='node1',
                    pres_style_idx=0,
                    pres_style_cnt=3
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
                model_id='{729DC15F-8884-4D04-BE93-AD9A134C99A0}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        ch_max=CtChildMax(
                            val=0
                        ),
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                    pres_name='parentText',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
                    pres_style_cnt=3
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
                model_id='{F5A6B133-1EFE-4696-B2F5-83299B17DBDD}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                    pres_name='negativeSpace',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{154EB3C3-8DDD-450D-8565-C1454672828E}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                    pres_name='childText',
                    pres_style_lbl='conFgAcc1',
                    pres_style_idx=1,
                    pres_style_cnt=3
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{D228189E-4DE6-4C15-BA6B-580A06BBE021}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{FF7E39A4-2AE3-462D-8EB9-601EBFDD3943}',
                    pres_name='spaceBetweenRectangles',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{E09E2836-3EF6-45E4-AE86-2CF466B355DF}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                    pres_name='parentLin',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                    pres_name='parentLeftMargin',
                    pres_style_lbl='node1',
                    pres_style_idx=1,
                    pres_style_cnt=3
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
                model_id='{94C881B7-9C0B-4FEE-8CDB-EC9376DA67A3}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        ch_max=CtChildMax(
                            val=0
                        ),
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                    pres_name='parentText',
                    pres_style_lbl='node1',
                    pres_style_idx=2,
                    pres_style_cnt=3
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
                model_id='{754D8052-5098-4050-BEE9-FA0490150674}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_assoc_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                    pres_name='negativeSpace',
                    pres_style_cnt=0
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{1624522F-649F-4321-86F1-94846B88F337}',
                type_value=StPtType.PRES
            ),
            CtPt(
                pr_set=CtElemPropSet(
                    pres_layout_vars=CtLayoutVariablePropertySet(
                        bullet_enabled=CtBulletEnabled(
                            val=True
                        )
                    ),
                    pres_assoc_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                    pres_name='childText',
                    pres_style_lbl='conFgAcc1',
                    pres_style_idx=2,
                    pres_style_cnt=3
                ),
                sp_pr=CtShapeProperties(

                ),
                model_id='{F1365A1B-AEBD-4394-BB4A-4FD93ABEF638}',
                type_value=StPtType.PRES
            ),
        ]
    ),
    cxn_lst=CtCxnList(
        cxn=[
            CtCxn(
                model_id='{0D540088-96BB-4126-8FD0-C20FC4B05131}',
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                src_ord=0,
                dest_ord=0,
                par_trans_id='{B8A7512B-6B55-401D-917F-ED48EA840000}',
                sib_trans_id='{ACF89A07-B067-459D-8648-8DC6675E2C24}'
            ),
            CtCxn(
                model_id='{EC877EB0-AB4C-4510-8AA5-E9E7AE9477DE}',
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                src_ord=1,
                dest_ord=0,
                par_trans_id='{803F5A71-6A7C-46F2-BDB0-5E8AD6371437}',
                sib_trans_id='{FF7E39A4-2AE3-462D-8EB9-601EBFDD3943}'
            ),
            CtCxn(
                model_id='{885D6BCE-3B11-45BA-A90D-83BE4938BB9A}',
                type_value=StCxnType.PRES_OF,
                src_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                dest_id='{BEDA8E25-BDC8-4169-BB3F-A5089091E57E}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{658D6DED-EB5D-48B4-946D-940DEA18463A}',
                type_value=StCxnType.PRES_OF,
                src_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                dest_id='{729DC15F-8884-4D04-BE93-AD9A134C99A0}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{7120595D-8385-49D2-8553-A4694CC2BEFE}',
                type_value=StCxnType.PRES_OF,
                src_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                dest_id='{ABBFFC1D-C209-428E-A439-F29E8BD3626E}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{6A69AF1C-E2A2-468D-9616-496EA7F68C32}',
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{6E783AAD-C7CB-495F-A819-B60A42732337}',
                sib_trans_id='{1858B730-3CAF-456D-9D67-8FE7D37DD423}'
            ),
            CtCxn(
                model_id='{49782E7B-865B-4622-BE4A-D4BCAC15B2E5}',
                type_value=StCxnType.PRES_OF,
                src_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                dest_id='{94C881B7-9C0B-4FEE-8CDB-EC9376DA67A3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{2348A891-4F99-4823-9004-761A1DF8BB3C}',
                type_value=StCxnType.PRES_OF,
                src_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                dest_id='{754D8052-5098-4050-BEE9-FA0490150674}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{7CDCCC99-5370-4E20-A398-DFB1D17E3F69}',
                type_value=StCxnType.PRES_OF,
                src_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                dest_id='{F5A6B133-1EFE-4696-B2F5-83299B17DBDD}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{0D81DEE1-4B9D-49AB-8938-8D6624603C56}',
                type_value=StCxnType.PRES_OF,
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{F41F3461-5D31-4AFD-97C1-FB8EE406CC39}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{D27271B6-92B0-4B87-A147-63252A22031E}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                dest_id='{ABBFFC1D-C209-428E-A439-F29E8BD3626E}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{D40CFE13-3F78-4365-9389-2AD66EF287D8}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                dest_id='{BEDA8E25-BDC8-4169-BB3F-A5089091E57E}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{8785A8E3-0C82-470F-AC8E-4871483BAA8D}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{C1196124-FB41-4127-ACA1-E937855C994F}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{1FCCA845-CDE8-4BFC-9E13-686430906C3C}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{E69C432B-90BC-4ABD-87CA-31144D9DEE3F}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{97A1AEC0-6861-4CC1-8E62-DBA324F9D877}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{5B4D6D5B-FD54-40B7-B57D-5D5EF43F9E49}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{53EDF7F4-9EB7-400E-98E9-DB8CFB3267DA}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{B653C5A6-17B1-4C70-96E0-6664801DDCDE}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                dest_id='{729DC15F-8884-4D04-BE93-AD9A134C99A0}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{CCAAB5EB-F898-40D0-AF4C-BB34F08B86B2}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                dest_id='{F5A6B133-1EFE-4696-B2F5-83299B17DBDD}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{6DC13167-59D9-4569-A60E-DBDEAD4422AA}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{154EB3C3-8DDD-450D-8565-C1454672828E}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{DB1B63A2-8217-4A67-AB30-D6D0152D8CAC}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{D228189E-4DE6-4C15-BA6B-580A06BBE021}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{D55813C8-57A1-4F61-942E-84EAD16E9D17}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{E09E2836-3EF6-45E4-AE86-2CF466B355DF}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{18FB7420-79CF-444A-A617-059C32D207B1}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                src_ord=8,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{40036E5E-131E-4D3F-9A0D-9F083ED42FF2}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                dest_id='{94C881B7-9C0B-4FEE-8CDB-EC9376DA67A3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{8AC1B716-9B1B-4D58-8E3B-6520D5975C2D}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                dest_id='{754D8052-5098-4050-BEE9-FA0490150674}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{170E69F7-4C18-4132-9165-34787E480862}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{1624522F-649F-4321-86F1-94846B88F337}',
                src_ord=9,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{06E5372D-F2E7-4907-B3B1-BF8530E28BDD}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{F1365A1B-AEBD-4394-BB4A-4FD93ABEF638}',
                src_ord=10,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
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
                            'relId': 'rId38',
                            'minVer': 'http://schemas.openxmlformats.org/drawingml/2006/diagram',
                        }
                    ),
                ],
                uri='http://schemas.microsoft.com/office/drawing/2008/diagram'
            ),
        ]
    )
)
