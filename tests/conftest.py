# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2020-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import utilo

pytest_plugins = ['pytester', 'xdist']  # pylint: disable=invalid-name

ROOT = utilo.baw_root(__file__)
PATH = utilo.join(ROOT, 'train.py')
RESULT = utilo.join(ROOT, 'germania_data/nltk_data/tokenizers/punkt_tab/science')  # yapf:disable


def pytest_sessionstart(session):  # pylint:disable=W0613
    """Run training before test execution."""
    if is_ci():
        # generation on github is executed via docker
        return
    if utilo.exists(RESULT):
        return
    utilo.run(f'python {PATH}')


def is_ci() -> bool:
    """\
    >>> is_ci() in (True, False)
    True
    """
    # jenkins or github
    result = utilo.str2bool(os.environ.get('JENKINS_HOME', 'False'))
    result |= utilo.str2bool(os.environ.get('CI', 'False'))
    return result
