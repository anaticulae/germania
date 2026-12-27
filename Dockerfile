# =============================================================================
# C O P Y R I G H T
# -----------------------------------------------------------------------------
# Copyright (c) 2022-2023 by Helmut Konrad Schewe. All rights reserved.
# This file is property of Helmut Konrad Schewe. Any unauthorized copy,
# use or distribution is an offensive act against international law and may
# be prosecuted under federal law. Its content is company confidential.
# =============================================================================

FROM ghcr.io/anaticulae/baw:v1.91.3

WORKDIR /workspace

COPY pyproject.toml LICENSE README .

RUN pip install .[dev]
RUN pip install .

RUN chmod 1777 /tmp

ARG UID=1000
ARG GID=1000

RUN addgroup -g ${GID} developer && \
    adduser -D -u ${UID} -G developer -h /home/developer developer

USER developer

COPY --chown=${UID}:${GID} . .

RUN python train.py

ENTRYPOINT ["sh", "-c"]
