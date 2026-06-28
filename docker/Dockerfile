FROM mambaorg/micromamba:1.5.10-bookworm-slim

ARG BLOBTOOLKIT_VERSION=4.5.3
ARG BLOBTOOLKIT_HOST_VERSION=4.5.0
ARG BLOBTOOLKIT_API_URL=https://github.com/genomehubs/blobtoolkit/releases/download/4.5.0/blobtoolkit-api-linux
ARG BLOBTOOLKIT_API_SHA256=fcb2f70c6faf296fde3e2e5a5857859003e15285d5649fbd525dfab2827622ba
ARG BLOBTOOLKIT_VIEWER_URL=https://github.com/genomehubs/blobtoolkit/releases/download/4.5.0/blobtoolkit-viewer-linux
ARG BLOBTOOLKIT_VIEWER_SHA256=d8583ea7ec1f11687d57cff51991f45d0ed24d003bda5f3ea47830c02c9b5b4b

USER root

ENV DEBIAN_FRONTEND=noninteractive

RUN set -eux; \
    for attempt in 1 2 3 4 5; do \
      if apt-get -o Acquire::Retries=3 update \
       && apt-get -o Acquire::Retries=3 install -y --no-install-recommends \
            bash \
            ca-certificates \
            coreutils \
            curl \
            findutils \
            grep \
            gzip \
            less \
            procps \
            sed \
            tar \
            xvfb \
            xz-utils; then \
        break; \
      fi; \
      if [ "${attempt}" = "5" ]; then exit 1; fi; \
      apt-get clean; \
      rm -rf /var/lib/apt/lists/*; \
      sleep 5; \
    done; \
    rm -rf /var/lib/apt/lists/*

USER mambauser

ENV PATH=/opt/conda/bin:${PATH}

RUN micromamba install -y -n base \
      -c conda-forge \
      -c bioconda \
      pip \
      "python=3.11" \
      "blobtoolkit=${BLOBTOOLKIT_VERSION}" \
      firefox \
      geckodriver \
 && python -m pip install --no-cache-dir --no-deps \
      "blobtoolkit-host==${BLOBTOOLKIT_HOST_VERSION}" \
 && micromamba clean -a -y

USER root

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

RUN set -eux; \
    curl --retry 5 --retry-delay 5 --retry-all-errors -fsSL "${BLOBTOOLKIT_API_URL}" -o /usr/local/bin/blobtoolkit-api-linux; \
    echo "${BLOBTOOLKIT_API_SHA256}  /usr/local/bin/blobtoolkit-api-linux" | sha256sum -c -; \
    chmod 0755 /usr/local/bin/blobtoolkit-api-linux; \
    ln -sf /usr/local/bin/blobtoolkit-api-linux /usr/local/bin/blobtoolkit-api; \
    curl --retry 5 --retry-delay 5 --retry-all-errors -fsSL "${BLOBTOOLKIT_VIEWER_URL}" -o /usr/local/bin/blobtoolkit-viewer-linux; \
    echo "${BLOBTOOLKIT_VIEWER_SHA256}  /usr/local/bin/blobtoolkit-viewer-linux" | sha256sum -c -; \
    chmod 0755 /usr/local/bin/blobtoolkit-viewer-linux; \
    ln -sf /usr/local/bin/blobtoolkit-viewer-linux /usr/local/bin/blobtoolkit-viewer

RUN set -eux; \
    mkdir -p \
      /opt/blobtoolkit/share/doc/blobtoolkit \
      /opt/blobtoolkit/share/licenses/blobtoolkit \
      /opt/blobtoolkit/share/testdata; \
    ln -sf /opt/conda/bin/blobtools /usr/local/bin/blobtools; \
    ln -sf /opt/conda/bin/btk /usr/local/bin/btk; \
    ln -sf /opt/conda/bin/python /usr/local/bin/python; \
    ln -sf /opt/conda/bin/python3 /usr/local/bin/python3; \
    micromamba list -n base > /opt/blobtoolkit/share/doc/blobtoolkit/conda-packages.txt; \
    python -m pip freeze > /opt/blobtoolkit/share/doc/blobtoolkit/pip-freeze.txt; \
    { \
      printf "upstream_repo=https://github.com/genomehubs/blobtoolkit\n"; \
      printf "upstream_tag=%s\n" "${BLOBTOOLKIT_VERSION}"; \
      printf "runtime_source=bioconda::blobtoolkit=%s\n" "${BLOBTOOLKIT_VERSION}"; \
      printf "optional_host=pypi::blobtoolkit-host==%s\n" "${BLOBTOOLKIT_HOST_VERSION}"; \
      printf "viewer_api_assets=github-release-4.5.0 blobtoolkit-api-linux sha256:%s\n" "${BLOBTOOLKIT_API_SHA256}"; \
      printf "viewer_client_assets=github-release-4.5.0 blobtoolkit-viewer-linux sha256:%s\n" "${BLOBTOOLKIT_VIEWER_SHA256}"; \
      printf "version_note=GitHub Releases currently stop at 4.5.0; the Python CLI version is pinned to the 4.5.3 tag and Bioconda package.\n"; \
      printf "pipeline_note=The production BlobToolKit analysis workflow is the external sanger-tol/blobtoolkit Nextflow pipeline and is not bundled in this tool image.\n"; \
      printf "platform_note=Viewer/API release binaries are linux x86_64, so this TAFFISH image is validated as linux/amd64 only.\n"; \
    } > /opt/blobtoolkit/share/doc/blobtoolkit/source.txt; \
    if [ -d /opt/conda/share/licenses/blobtoolkit ]; then \
      cp -a /opt/conda/share/licenses/blobtoolkit/. /opt/blobtoolkit/share/licenses/blobtoolkit/; \
    else \
      printf "BlobToolKit is distributed under the MIT license. See https://github.com/genomehubs/blobtoolkit\n" > /opt/blobtoolkit/share/licenses/blobtoolkit/LICENSE-note.txt; \
    fi

RUN cat > /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh <<'EOF'
#!/bin/sh
set -eu

tmp="${1:-/tmp/taf-blobtoolkit-smoke-$$}"
rm -rf "$tmp"
mkdir -p "$tmp"
cd "$tmp"

cat > assembly.fa <<'FASTA'
>contig_alpha
ACGTACGTACGTACGTACGTACGT
>contig_beta
ACGTNNNNACGT
FASTA

blobtools create --fasta assembly.fa BlobDir
test -s BlobDir/meta.json
test -s BlobDir/identifiers.json
test -s BlobDir/gc.json
test -s BlobDir/length.json
test -s BlobDir/ncount.json

python - <<'PY'
import json
with open("BlobDir/meta.json", encoding="utf-8") as fh:
    meta = json.load(fh)
with open("BlobDir/identifiers.json", encoding="utf-8") as fh:
    identifiers = json.load(fh)
with open("BlobDir/length.json", encoding="utf-8") as fh:
    lengths = json.load(fh)
assert meta["id"] == "BlobDir"
assert meta["records"] == 2
assert meta["assembly"]["scaffold-count"] == 2
assert meta["assembly"]["span"] == 36
assert identifiers["values"] == ["contig_alpha", "contig_beta"]
assert lengths["values"] == [24, 12]
PY

blobtools validate --basic BlobDir
blobtools filter --param length--Min=20 --table table.tsv --summary summary.json BlobDir
test -s table.tsv
test -s summary.json
grep -F "contig_alpha" table.tsv >/dev/null
if grep -F "contig_beta" table.tsv >/dev/null; then
  echo "unexpected filtered contig_beta in table.tsv" >&2
  exit 1
fi

rm -rf "$tmp"
EOF

RUN set -eux; \
    chmod 0755 /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh; \
    blobtools --version 2>&1 | grep -Fx "blobtoolkit v${BLOBTOOLKIT_VERSION}" >/dev/null; \
    btk --version 2>&1 | grep -Fx "blobtoolkit v${BLOBTOOLKIT_VERSION}" >/dev/null; \
    blobtools --help 2>&1 | grep -F "BlobTools2 - assembly exploration" >/dev/null; \
    { btk 2>&1 || true; } | grep -F "BlobToolKit - assembly exploration" >/dev/null; \
    blobtools create --help 2>&1 | grep -F "Add data to a BlobDir" >/dev/null; \
    blobtools filter --help 2>&1 | grep -F "Filter a BlobDir" >/dev/null; \
    blobtools validate --help 2>&1 | grep -F "Validate a BlobDir" >/dev/null; \
    blobtools view --help 2>&1 | grep -F "Generate plots using BlobToolKit Viewer" >/dev/null; \
    blobtools host --help 2>&1 | grep -F "Deprecated. Host a collection of BlobDirs" >/dev/null; \
    python -c 'import importlib.metadata as md; import blobtools, btk, selenium, pyvirtualdisplay, ujson, yaml; from blobtoolkit_host import host; assert md.version("blobtoolkit") == "4.5.3"; assert md.version("blobtoolkit-host") == "4.5.0"; print(blobtools.__version__)' | grep -Fx "blobtoolkit v${BLOBTOOLKIT_VERSION}" >/dev/null; \
    test -x /usr/local/bin/blobtoolkit-api; \
    test -x /usr/local/bin/blobtoolkit-viewer; \
    test -x "$(command -v firefox)"; \
    geckodriver --version 2>&1 | grep -iF "geckodriver" >/dev/null; \
    test -x "$(command -v Xvfb)"; \
    /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh /tmp/blobtoolkit-build-blobdir

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=blobtoolkit
