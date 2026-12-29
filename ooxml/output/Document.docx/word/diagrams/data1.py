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
                model_id='{92DA85E7-FF35-4F0F-9EAC-F37DCD36F2C4}',
                type_value=StCxnType.PRES_OF,
                src_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                dest_id='{754D8052-5098-4050-BEE9-FA0490150674}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{99D879BB-6D98-4AF0-95FF-635BE2E439AA}',
                type_value=StCxnType.PRES_OF,
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{0241C124-4A0A-4294-BF21-5C90C5DC06AF}',
                type_value=StCxnType.PRES_OF,
                src_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                dest_id='{F5A6B133-1EFE-4696-B2F5-83299B17DBDD}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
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
                model_id='{6A69AF1C-E2A2-468D-9616-496EA7F68C32}',
                src_id='{F234BCEC-6073-447A-AE27-5A711EA9B02B}',
                dest_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                src_ord=2,
                dest_ord=0,
                par_trans_id='{6E783AAD-C7CB-495F-A819-B60A42732337}',
                sib_trans_id='{1858B730-3CAF-456D-9D67-8FE7D37DD423}'
            ),
            CtCxn(
                model_id='{F3796A6C-9079-4E16-8C0A-1A8B51DCB979}',
                type_value=StCxnType.PRES_OF,
                src_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                dest_id='{ABBFFC1D-C209-428E-A439-F29E8BD3626E}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{24B82120-6FC4-467D-996E-E215482FCCE1}',
                type_value=StCxnType.PRES_OF,
                src_id='{C152DEE9-0C99-47F2-9D77-9C596C51F41B}',
                dest_id='{94C881B7-9C0B-4FEE-8CDB-EC9376DA67A3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{C0EAFB39-5DB4-4E88-9955-A5586640750D}',
                type_value=StCxnType.PRES_OF,
                src_id='{2233FC90-28FF-4E61-886E-4273680BB6D3}',
                dest_id='{729DC15F-8884-4D04-BE93-AD9A134C99A0}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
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
                model_id='{1B4B5DBA-2CC4-47AA-89E5-C9A69F61713B}',
                type_value=StCxnType.PRES_OF,
                src_id='{4B6711F0-9784-4ECD-A01A-61C95ED41683}',
                dest_id='{BEDA8E25-BDC8-4169-BB3F-A5089091E57E}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{DACB7665-D64A-4E10-983D-428B411E985E}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{962FFA73-7C4C-459D-9334-42C9732F9607}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                dest_id='{ABBFFC1D-C209-428E-A439-F29E8BD3626E}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{3DBDEF2D-80AC-4E5B-A7AC-038A568C5F31}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{928A5A45-95B1-4D49-9D44-D226F93A92D7}',
                dest_id='{BEDA8E25-BDC8-4169-BB3F-A5089091E57E}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{4D5F452C-40F7-4572-BD7F-23173A4DC986}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{C1196124-FB41-4127-ACA1-E937855C994F}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{CFE451BC-D6D7-4A35-BACF-08DD9664B244}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{E69C432B-90BC-4ABD-87CA-31144D9DEE3F}',
                src_ord=2,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{69C158FB-AD38-4818-A6DD-33197CFA1250}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{5B4D6D5B-FD54-40B7-B57D-5D5EF43F9E49}',
                src_ord=3,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{68653D2D-B819-4D16-9A29-83C87D41D65C}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                src_ord=4,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{27A721B9-2B93-4FB8-B2AB-C164CDC91F15}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                dest_id='{729DC15F-8884-4D04-BE93-AD9A134C99A0}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{B5F93623-D82E-428C-B31D-E14E11E305CD}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{714E05C5-0C60-4C73-B9E9-9AD9615E5B5F}',
                dest_id='{F5A6B133-1EFE-4696-B2F5-83299B17DBDD}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{BC963ED6-D4F0-478D-BE85-E5D519D77532}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{154EB3C3-8DDD-450D-8565-C1454672828E}',
                src_ord=5,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{04D51DF0-E398-42EC-8F32-B28F67460B18}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{D228189E-4DE6-4C15-BA6B-580A06BBE021}',
                src_ord=6,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{1F65EB36-4BF3-4341-BA6F-B5C5865F2568}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{E09E2836-3EF6-45E4-AE86-2CF466B355DF}',
                src_ord=7,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{0266B09A-CF9F-4D5D-8495-9E90F9E530DD}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                src_ord=8,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{DEDA293B-13D0-4341-BB99-649283373671}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                dest_id='{94C881B7-9C0B-4FEE-8CDB-EC9376DA67A3}',
                src_ord=0,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{2BD499AF-B1E1-4229-AF4F-1231800BD4F0}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{41AAB4C1-E472-4856-AA34-0E2326939948}',
                dest_id='{754D8052-5098-4050-BEE9-FA0490150674}',
                src_ord=1,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{AAD0B3E0-F825-40CA-AF76-475A12D37BC5}',
                type_value=StCxnType.PRES_PAR_OF,
                src_id='{EBC89927-B953-4BAF-8E05-2A50C0B48C33}',
                dest_id='{1624522F-649F-4321-86F1-94846B88F337}',
                src_ord=9,
                dest_ord=0,
                pres_id='urn:microsoft.com/office/officeart/2005/8/layout/list1'
            ),
            CtCxn(
                model_id='{0E3C05AD-B07B-492B-B5F2-FB40472CAB39}',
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
                            'relId': 'rId14',
                            'minVer': 'http://schemas.openxmlformats.org/drawingml/2006/diagram',
                        }
                    ),
                ],
                uri='http://schemas.microsoft.com/office/drawing/2008/diagram'
            ),
        ]
    )
)
