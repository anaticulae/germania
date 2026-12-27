# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import hugedata
import pytest
import utilo

import science_text.improve
import science_text.train


@pytest.mark.filterwarnings("ignore:Security Warning:RuntimeWarning")
def test_train(testdir):
    root = testdir.tmpdir
    sources = hugedata.RESOURCES[0:3]
    science_text.train.setup(root=root, source=sources)
    current = utilo.file_count(root)
    assert current == 4


@pytest.mark.filterwarnings("ignore:Security Warning:RuntimeWarning")
def test_improve(testdir):
    root = testdir.tmpdir
    science_text.improve.setup(root)
    current = utilo.file_count(root)
    assert current == 4
