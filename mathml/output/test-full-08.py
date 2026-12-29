from mathml.models.org.w3.pkg_1998.math.math_ml import Apply
from mathml.models.org.w3.pkg_1998.math.math_ml import Ci
from mathml.models.org.w3.pkg_1998.math.math_ml import Csymbol
from mathml.models.org.w3.pkg_1998.math.math_ml import Math
from mathml.models.org.w3.pkg_1998.math.math_ml import Mo
from mathml.models.org.w3.pkg_1998.math.math_ml import Mrow


obj = Math(
    choice=[
        Apply(
            choice=[
                Csymbol(
                    content=[
                        'exp',
                    ],
                    cd='arith1'
                ),
                Csymbol(
                    content=[
                        Mrow(
                            choice=[
                                Ci(
                                    content=[
                                        'a',
                                    ]
                                ),
                                Mo(
                                    content=[
                                        '+',
                                    ]
                                ),
                                Ci(
                                    content=[
                                        'b',
                                    ]
                                ),
                            ]
                        ),
                    ],
                    type_value='uninterpreted-presentation'
                ),
                Ci(
                    content=[
                        'n',
                    ]
                ),
            ]
        ),
    ]
)
