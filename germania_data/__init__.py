# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2021-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import ltk_data
import utilo

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
GERMANIA = utilo.join(ROOT, 'germania_data')
NLTK_DATA = os.path.join(GERMANIA, 'nltk_data')
# ensure that path exists, this is required to run data generator later
# os.makedirs(NLTK_DATA, exist_ok=True)
# TODO: REPLACE WITH KNLP
ltk_data.add_nltk_path(NLTK_DATA)

load_data = lambda x: ltk_data.LazyNames(utilo.join(GERMANIA, f'{x}.dict'))

NAMES = load_data('names')
PRESS = load_data('press')
NOPERSON = load_data('noperson')
INSTITUTION = load_data('institution')
