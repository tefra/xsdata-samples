from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Approx
from mathml.models.org.w3.pkg_1998.math.math_ml import Bvar
from mathml.models.org.w3.pkg_1998.math.math_ml import Cbytes
from mathml.models.org.w3.pkg_1998.math.math_ml import Cerror
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Cn
from mathml.models.org.w3.pkg_1998.math.math_ml import Condition
from mathml.models.org.w3.pkg_1998.math.math_ml import Cos
from mathml.models.org.w3.pkg_1998.math.math_ml import Cs
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import Eq
from mathml.models.org.w3.pkg_1998.math.math_ml import Eulergamma
from mathml.models.org.w3.pkg_1998.math.math_ml import Exists
from mathml.models.org.w3.pkg_1998.math.math_ml import Forall
from mathml.models.org.w3.pkg_1998.math.math_ml import In
from mathml.models.org.w3.pkg_1998.math.math_ml import List
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mglyph
from mathml.models.org.w3.pkg_1998.math.math_ml import Mi
from mathml.models.org.w3.pkg_1998.math.math_ml import MstyleGeneralattributesAlignmentscope
from mathml.models.org.w3.pkg_1998.math.math_ml import MstyleGeneralattributesDir
from mathml.models.org.w3.pkg_1998.math.math_ml import Not
from mathml.models.org.w3.pkg_1998.math.math_ml import Plus
from mathml.models.org.w3.pkg_1998.math.math_ml import Power
from mathml.models.org.w3.pkg_1998.math.math_ml import Share
from mathml.models.org.w3.pkg_1998.math.math_ml import Sin
from mathml.models.org.w3.pkg_1998.math.math_ml import Tendsto


obj = Math(
    choice=[
        Mi(
            content=[
                Mglyph(

                ),
            ]
        ),
        Apply(
            choice=[
                Cs(

                ),
                Cbytes(
                    value=b''
                ),
                Share(

                ),
                Cerror(
                    choice=[
                        Csymbol(
                            cd='s'
                        ),
                    ]
                ),
            ]
        ),
        Apply(
            choice=[
                List(

                ),
                Apply(
                    choice=[
                        Approx(

                        ),
                        Bvar(
                            ci_or_semantics_or_degree=[
                                Ci(
                                    content=[
                                        'x',
                                    ]
                                ),
                            ]
                        ),
                        Eulergamma(

                        ),
                        Cn(
                            content=[
                                '0.5772156649',
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Tendsto(
                            type_value='above'
                        ),
                        Apply(
                            choice=[
                                Power(
                                    other='ss'
                                ),
                                Ci(
                                    content=[
                                        'x',
                                    ]
                                ),
                                Cn(
                                    content=[
                                        '2',
                                    ]
                                ),
                            ]
                        ),
                        Apply(
                            choice=[
                                Power(

                                ),
                                Ci(
                                    content=[
                                        'a',
                                    ]
                                ),
                                Cn(
                                    content=[
                                        '2',
                                    ]
                                ),
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Eq(

                        ),
                        Apply(
                            choice=[
                                Not(

                                ),
                                Apply(
                                    choice=[
                                        Forall(

                                        ),
                                        Bvar(
                                            ci_or_semantics_or_degree=[
                                                Ci(
                                                    content=[
                                                        's',
                                                    ]
                                                ),
                                            ]
                                        ),
                                        Condition(
                                            choice=Apply(
                                                choice=[
                                                    In(

                                                    ),
                                                    Ci(
                                                        content=[
                                                            's',
                                                        ]
                                                    ),
                                                    Ci(
                                                        content=[
                                                            'S',
                                                        ]
                                                    ),
                                                ]
                                            )
                                        ),
                                        Apply(
                                            choice=[
                                                In(

                                                ),
                                                Apply(
                                                    choice=[
                                                        Ci(
                                                            content=[
                                                                'f',
                                                            ]
                                                        ),
                                                        Ci(
                                                            content=[
                                                                'x',
                                                            ]
                                                        ),
                                                    ]
                                                ),
                                                Ci(
                                                    content=[
                                                        'T',
                                                    ]
                                                ),
                                            ]
                                        ),
                                    ]
                                ),
                            ]
                        ),
                        Apply(
                            choice=[
                                Exists(

                                ),
                                Bvar(
                                    ci_or_semantics_or_degree=[
                                        Ci(
                                            content=[
                                                's',
                                            ]
                                        ),
                                    ]
                                ),
                                Condition(
                                    choice=Apply(
                                        choice=[
                                            In(

                                            ),
                                            Ci(
                                                content=[
                                                    's',
                                                ]
                                            ),
                                            Ci(
                                                content=[
                                                    'S',
                                                ]
                                            ),
                                        ]
                                    )
                                ),
                            ]
                        ),
                    ]
                ),
                Apply(
                    choice=[
                        Plus(

                        ),
                        Sin(

                        ),
                        Cos(

                        ),
                    ]
                ),
            ]
        ),
    ],
    mathcolor='blue',
    alignmentscope=[
        MstyleGeneralattributesAlignmentscope.TRUE,
    ],
    dir=MstyleGeneralattributesDir.RTL,
    other_attributes={
        '{http://www.w3.org/XML/1998/namespace}lang': 'en',
        '{http://www.w3.org/XML/1998/namespace}space': 'preserve',
    }
)
