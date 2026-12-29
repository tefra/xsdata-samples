from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Menclose
from mathml.models.org.w3.pkg_1998.math.math_ml import Mlongdiv
from mathml.models.org.w3.pkg_1998.math.math_ml import MlongdivAttributesLongdivstyle
from mathml.models.org.w3.pkg_1998.math.math_ml import Mn
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mscarries
from mathml.models.org.w3.pkg_1998.math.math_ml import Mscarry
from mathml.models.org.w3.pkg_1998.math.math_ml import MscarryAttributesCrossout
from mathml.models.org.w3.pkg_1998.math.math_ml import Msgroup
from mathml.models.org.w3.pkg_1998.math.math_ml import Msline
from mathml.models.org.w3.pkg_1998.math.math_ml import Msrow
from mathml.models.org.w3.pkg_1998.math.math_ml import Mstack
from mathml.models.org.w3.pkg_1998.math.math_ml import MstyleGeneralattributesDir
from mathml.models.org.w3.pkg_1998.math.math_ml import NoneType


obj = Math(
    choice=[
        Mstack(
            choice=[
                Mn(
                    content=[
                        '424',
                    ]
                ),
                Msrow(
                    choice=[
                        Mo(
                            content=[
                                '+',
                            ]
                        ),
                        NoneType(

                        ),
                        Mn(
                            content=[
                                '33',
                            ]
                        ),
                    ]
                ),
                Msline(

                ),
            ]
        ),
        Mstack(
            choice=[
                Mscarries(
                    choice=[
                        Mscarry(
                            choice=[
                                NoneType(

                                ),
                            ],
                            crossout=[
                                MscarryAttributesCrossout.UPDIAGONALSTRIKE,
                            ]
                        ),
                        Menclose(
                            choice=[
                                Mn(
                                    content=[
                                        '10',
                                    ]
                                ),
                            ],
                            notation='bottom'
                        ),
                    ]
                ),
                Mn(
                    content=[
                        '52',
                    ]
                ),
                Msrow(
                    choice=[
                        Mo(
                            content=[
                                '-',
                            ]
                        ),
                        Mn(
                            content=[
                                ' 7',
                            ]
                        ),
                    ]
                ),
                Msline(

                ),
                Mn(
                    content=[
                        '45',
                    ]
                ),
            ]
        ),
        Mlongdiv(
            choice=[
                Mn(
                    content=[
                        ' 435.3',
                    ]
                ),
                Mn(
                    content=[
                        ' 3 ',
                    ]
                ),
                Mn(
                    content=[
                        ' 1306',
                    ]
                ),
                Msgroup(
                    choice=[
                        Msgroup(
                            choice=[
                                Mn(
                                    content=[
                                        ' 12',
                                    ]
                                ),
                                Msline(
                                    length=2
                                ),
                            ]
                        ),
                        Msgroup(
                            choice=[
                                Mn(
                                    content=[
                                        ' 10',
                                    ]
                                ),
                                Mn(
                                    content=[
                                        ' 9',
                                    ]
                                ),
                                Msline(
                                    length=2
                                ),
                            ]
                        ),
                        Msgroup(
                            choice=[
                                Mn(
                                    content=[
                                        ' 16',
                                    ]
                                ),
                                Mn(
                                    content=[
                                        ' 15',
                                    ]
                                ),
                                Msline(
                                    length=2
                                ),
                            ]
                        ),
                        Msgroup(
                            choice=[
                                Mn(
                                    content=[
                                        ' 1.0',
                                    ]
                                ),
                                Mn(
                                    content=[
                                        ' 9',
                                    ]
                                ),
                                Msline(
                                    length=3
                                ),
                                Mn(
                                    content=[
                                        ' 1',
                                    ]
                                ),
                            ],
                            position=-1
                        ),
                    ],
                    position=2,
                    shift=-1
                ),
            ],
            longdivstyle=MlongdivAttributesLongdivstyle.LEFTTOP
        ),
    ],
    dir=MstyleGeneralattributesDir.RTL
)
