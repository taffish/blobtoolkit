FROM mambaorg/micromamba:1.5.10-bookworm-slim

ARG BLOBTOOLKIT_TAG=4.5.5
ARG BLOBTOOLKIT_RUNTIME_VERSION=4.5.4
ARG BLOBTOOLKIT_CONDA_VERSION=4.5.3
ARG BLOBTOOLKIT_HOST_VERSION=4.5.1
ARG BLOBTOOLKIT_SOURCE_URL=https://github.com/genomehubs/blobtoolkit/archive/refs/tags/4.5.5.tar.gz
ARG BLOBTOOLKIT_SOURCE_SHA256=b76b5f509e7c935ec8c56bd27d13f53b8a53bdf5bb82425707131d6bda33afaa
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
      "blobtoolkit=${BLOBTOOLKIT_CONDA_VERSION}" \
      firefox \
      geckodriver \
 && micromamba clean -a -y

RUN set -eux; \
    src=/tmp/blobtoolkit-source; \
    archive=/tmp/blobtoolkit.tar.gz; \
    curl --retry 5 --retry-delay 5 --retry-all-errors -fsSL "${BLOBTOOLKIT_SOURCE_URL}" -o "$archive"; \
    echo "${BLOBTOOLKIT_SOURCE_SHA256}  $archive" | sha256sum -c -; \
    mkdir -p "$src"; \
    tar -xzf "$archive" --strip-components=1 -C "$src"; \
    python -m pip install --no-cache-dir --no-deps --no-build-isolation \
      "$src/src/blobtoolkit-host" \
      "$src"; \
    rm -rf "$src" "$archive"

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
      printf "upstream_tag=%s\n" "${BLOBTOOLKIT_TAG}"; \
      printf "upstream_source=%s sha256:%s\n" "${BLOBTOOLKIT_SOURCE_URL}" "${BLOBTOOLKIT_SOURCE_SHA256}"; \
      printf "runtime_version=%s\n" "${BLOBTOOLKIT_RUNTIME_VERSION}"; \
      printf "dependency_base=bioconda::blobtoolkit=%s\n" "${BLOBTOOLKIT_CONDA_VERSION}"; \
      printf "optional_host=upstream-source::blobtoolkit-host==%s\n" "${BLOBTOOLKIT_HOST_VERSION}"; \
      printf "viewer_api_assets=github-release-4.5.0 blobtoolkit-api-linux sha256:%s\n" "${BLOBTOOLKIT_API_SHA256}"; \
      printf "viewer_client_assets=github-release-4.5.0 blobtoolkit-viewer-linux sha256:%s\n" "${BLOBTOOLKIT_VIEWER_SHA256}"; \
      printf "version_note=The upstream 4.5.5 tag still declares Python CLI version 4.5.4; Bioconda currently stops at 4.5.3, so the checksummed 4.5.5 source is installed over the dependency base.\n"; \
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

cat > compleasm.tsv <<'COMPLEASM'
# compleasm version is: 0.2.6
# The lineage dataset is: eukaryota_odb10 (Creation date: 2024-01-01, number of species: 70, number of BUSCOs: 2)
# Busco id	Status	Sequence	Start	End	Score	Length
EOG0001	Complete	contig_alpha	1	12	100.0	12
EOG0002	Fragmented	contig_beta	1	8	50.0	8
COMPLEASM

blobtools add --busco compleasm.tsv BlobDir
test -s BlobDir/eukaryota_odb10_busco.json
python - <<'PY'
import json
with open("BlobDir/meta.json", encoding="utf-8") as fh:
    meta = json.load(fh)
with open("BlobDir/eukaryota_odb10_busco.json", encoding="utf-8") as fh:
    busco = json.load(fh)
busco_parent = next(field for field in meta["fields"] if field["id"] == "busco")
compleasm = busco_parent["children"][0]
assert compleasm["tool"] == "compleasm"
assert compleasm["version"] == "0.2.6"
assert compleasm["count"] == 2
assert busco["keys"] == ["Complete", "Fragmented"]
assert busco["values"][0] == [["EOG0001", 0]]
assert busco["values"][1] == [["EOG0002", 1]]
PY

rm -rf "$tmp"
EOF

RUN set -eux; \
    chmod 0755 /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh; \
    blobtools --version 2>&1 | grep -Fx "blobtoolkit v${BLOBTOOLKIT_RUNTIME_VERSION}" >/dev/null; \
    btk --version 2>&1 | grep -Fx "blobtoolkit v${BLOBTOOLKIT_RUNTIME_VERSION}" >/dev/null; \
    blobtools --help 2>&1 | grep -F "BlobTools2 - assembly exploration" >/dev/null; \
    { btk 2>&1 || true; } | grep -F "BlobToolKit - assembly exploration" >/dev/null; \
    blobtools create --help 2>&1 | grep -F "Add data to a BlobDir" >/dev/null; \
    blobtools filter --help 2>&1 | grep -F "Filter a BlobDir" >/dev/null; \
    blobtools validate --help 2>&1 | grep -F "Validate a BlobDir" >/dev/null; \
    blobtools view --help 2>&1 | grep -F "Generate plots using BlobToolKit Viewer" >/dev/null; \
    blobtools host --help 2>&1 | grep -F "Deprecated. Host a collection of BlobDirs" >/dev/null; \
    python -c 'import importlib.metadata as md; import blobtools, btk, selenium, pyvirtualdisplay, ujson, yaml; from blobtoolkit_host import host; assert md.version("blobtoolkit") == "4.5.4"; assert md.version("blobtoolkit-host") == "4.5.1"; print(blobtools.__version__)' | grep -Fx "blobtoolkit v${BLOBTOOLKIT_RUNTIME_VERSION}" >/dev/null; \
    test -x /usr/local/bin/blobtoolkit-api; \
    test -x /usr/local/bin/blobtoolkit-viewer; \
    test -x "$(command -v firefox)"; \
    geckodriver --version 2>&1 | grep -iF "geckodriver" >/dev/null; \
    test -x "$(command -v Xvfb)"; \
    /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh /tmp/blobtoolkit-build-blobdir

WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=blobtoolkit
