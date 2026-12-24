import os

import ltk_data
import nltk
import utilo

import germania_data


def setup_nltk():
    # TODO: REMOVE LATER?
    utilo.log(f'NLTK: {nltk.data.path}\n')
    nltk.data.path.append(os.path.join(ltk_data.ROOT, 'ltk_data/data'))
    nltk.data.path.append(os.path.join(germania_data.ROOT, 'germania_data/nltk_data'))  # yapf:disable
    utilo.log(f'NLTK: {nltk.data.path}\n')


setup_nltk()
