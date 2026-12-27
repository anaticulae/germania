#!/usr/bin/env python
# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2022-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

import os

import nltk
import nltk.data
import nltk.pathsec
import nltk.tokenize.punkt
import utilo

import science_text.config


def setup(root):
    # pylint:disable=W0212
    science = nltk.data.find("tokenizers/punkt_tab/science")
    assert science
    germania = nltk.data.find("tokenizers/punkt_tab/german")
    assert germania
    tokenizer = nltk.data.find("tokenizers/punkt_tab/english")
    assert tokenizer
    if science:
        science = nltk.PunktTokenizer("science")
    germania = nltk.PunktTokenizer("german")
    tokenizer = nltk.PunktSentenceTokenizer()
    tokenizer._lang_vars = science_text.config.SPunktLanguageVars()
    if science:
        # science
        tokenizer._params.abbrev_types |= science._params.abbrev_types
        tokenizer._params.collocations |= science._params.collocations
        tokenizer._params.sent_starters |= science._params.sent_starters
        tokenizer._params.ortho_context |= science._params.ortho_context
    # german
    tokenizer._params.abbrev_types |= germania._params.abbrev_types
    tokenizer._params.collocations |= germania._params.collocations
    tokenizer._params.sent_starters |= germania._params.sent_starters
    tokenizer._params.ortho_context |= germania._params.ortho_context
    science_english_write(tokenizer, root)


def science_english_write(trained, root):
    base = os.path.join(
        root,
        'germania_data/nltk_data/tokenizers/punkt_tab/science_english',
    )
    dest = os.path.abspath(base)
    os.makedirs(dest, exist_ok=True)
    utilo.log(f'dump tokenizer: {dest}')
    # DISABLE CHECK TO GENERATE TOKENIZER IN LOCAL PATH
    nltk.pathsec.ensure_private_dir = lambda path, context: True
    nltk.tokenize.punkt.save_punkt_params(
        trained._params,  # pylint:disable=W0212
        dir=dest,
    )


if __name__ == "__main__":  # pragma: no cover
    import science_text
    setup(science_text.ROOT)
