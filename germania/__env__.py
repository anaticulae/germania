import ltk_data
import nltk
import utilo

import germania_data


def setup_nltk():
    # TODO: REMOVE LATER?
    utilo.debug(f'NLTK: {nltk.data.path}\n')
    nltk.data.path.append(utilo.join(ltk_data.ROOT, 'ltk_data/data'))
    nltk.data.path.append(germania_data.NLTK_DATA)
    utilo.debug(f'NLTK: {nltk.data.path}\n')


setup_nltk()
