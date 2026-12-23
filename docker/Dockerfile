# Linux AMD64 manifest for the dependency environment used in 4.5.5-r1.
# Refresh with buildx imagetools inspect only after verifying all locked inputs.
FROM mambaorg/micromamba:1.5.10-bookworm-slim@sha256:008e06cd8432eb558faa4738a092f30b38dd8db3137a5dd3fca57374a790825b AS runtime

ARG BLOBTOOLKIT_TAG=4.6.0
ARG BLOBTOOLKIT_RUNTIME_VERSION=4.6.0
ARG BLOBTOOLKIT_CONDA_VERSION=4.6.0
ARG BLOBTOOLKIT_HOST_VERSION=4.6.0
ARG BLOBTOOLKIT_SOURCE_URL=https://codeload.github.com/genomehubs/blobtoolkit/tar.gz/d50f420f1616520f7a2de02907eae02819fabd8c
ARG BLOBTOOLKIT_SOURCE_SHA256=31d8fe54aa1e94aa8c1be3985986fb675e77eb3a9c5b1cd3aaf9747850888176
ARG BLOBTOOLKIT_API_URL=https://github.com/genomehubs/blobtoolkit/releases/download/4.5.4/blobtoolkit-api-linux
ARG BLOBTOOLKIT_API_SHA256=1b51913a44953046b1ca71405f0d5c077e7e52462feda77c2ea6ca25e17674f2
ARG BLOBTOOLKIT_VIEWER_URL=https://github.com/genomehubs/blobtoolkit/releases/download/4.5.4/blobtoolkit-viewer-linux
ARG BLOBTOOLKIT_VIEWER_SHA256=0d8da51f3bfd7c146b100404bc9780c4df3d6453bee3b58014380c2345b25694

USER root

ENV DEBIAN_FRONTEND=noninteractive

# Debian bookworm receives updates. Record package versions in the image.
# On upstream archive changes check the Debian suite and signatures before retrying.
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
            fonts-dejavu-core libgtk-3-0 libdbus-glib-1-2 libasound2 libxt6 libx11-xcb1 less \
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

# Explicit linux-64 solution (Python 3.11, Bioconda BlobToolKit, Firefox,
# Selenium and genomehubs dependencies). Each line pins an exact artifact.
# If a URL disappears, recover those same bytes or re-solve and revalidate.
COPY docker/conda-linux-64.lock /opt/conda/conda-linux-64.lock
RUN --mount=type=tmpfs,target=/tmp set -eu; \
    mkdir -p /tmp/linux-64 /tmp/noarch; \
    xargs -n2 -P4 sh -ec ' \
      rel=${2#https://conda.anaconda.org/}; \
      dest=/tmp/${rel#*/}; \
      curl -fsSL --retry 4 --retry-all-errors "$2" -o "$dest"; \
      echo "$1  $dest" | sha256sum -c -' fetch < /opt/conda/conda-linux-64.lock; \
    { echo @EXPLICIT; sed -E 's@^[a-f0-9]+  https://conda.anaconda.org/[^/]+/@file:///tmp/@' /opt/conda/conda-linux-64.lock; } > /tmp/spec; \
    CONDA_PKGS_DIRS=/tmp/packages micromamba install -y -n base --always-copy --offline -f /tmp/spec; \
    python -V

# Host and CLI are installed together from the commit tagged 4.6.0. The two
# additional wheels fill dependencies missing from the Bioconda recipe.
# If any digest changes, stop and verify the original archives before rebuilding.
RUN --mount=type=tmpfs,target=/tmp set -eux; \
    src=/tmp/blobtoolkit-source; \
    archive=/tmp/blobtoolkit.tar.gz; \
    curl --retry 5 --retry-delay 5 --retry-all-errors -fsSL "${BLOBTOOLKIT_SOURCE_URL}" -o "$archive"; \
    echo "${BLOBTOOLKIT_SOURCE_SHA256}  $archive" | sha256sum -c -; \
    mkdir -p "$src" /opt/conda/share/licenses/taffish-blobtoolkit; \
    tar -xzf "$archive" --strip-components=1 -C "$src"; \
    cp "$src/LICENSE" /opt/conda/share/licenses/taffish-blobtoolkit/LICENSE; \
    cp "$src/src/viewer/LICENSE" /opt/conda/share/licenses/taffish-blobtoolkit/LICENSE-viewer; \
    python -m pip install --no-cache-dir --no-deps --no-build-isolation --force-reinstall \
      'https://files.pythonhosted.org/packages/f0/14/bb28f0f5bf13819321f2dd5a9984d4c6c4a1d856473907897edd9b227fb3/genomehubs-2.12.17-py3-none-manylinux2014_x86_64.whl#sha256=84d6ed9897cf3e71faf8bb180900bfa3913a7d8cfa220fab5e7400af72eb24f8' \
      'https://files.pythonhosted.org/packages/99/a0/527dd9b38cbb198e12ac1878a51cd86136222ffc1d131039e6286a6b57dc/geckodriver_autoinstaller-0.1.0-py3-none-any.whl#sha256=609236aab9c111af10685cab1ab5551ce86b471101b6add34642545bc7e84bdc' \
      "$src/src/blobtoolkit-host" "$src"; \
    python -m pip check

USER root

SHELL ["/bin/bash", "-o", "pipefail", "-c"]

# No Linux executables accompany 4.6.0. Keep the official x86-64 release
# pair together and compare checksums with the GitHub asset metadata on retry.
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
      printf "viewer_api_assets=github-release-4.5.4 blobtoolkit-api-linux sha256:%s\n" "${BLOBTOOLKIT_API_SHA256}"; \
      printf "viewer_client_assets=github-release-4.5.4 blobtoolkit-viewer-linux sha256:%s\n" "${BLOBTOOLKIT_VIEWER_SHA256}"; \
      printf "pipeline_note=The production BlobToolKit analysis workflow is the external sanger-tol/blobtoolkit Nextflow pipeline and is not bundled in this tool image.\n"; \
      printf "platform_note=Viewer/API release binaries are linux x86_64, so this TAFFISH image is validated as linux/amd64 only.\n"; \
    } > /opt/blobtoolkit/share/doc/blobtoolkit/source.txt; \
    dpkg-query -W > /opt/blobtoolkit/share/doc/blobtoolkit/debian-packages.txt; \
    cp /opt/conda/share/licenses/taffish-blobtoolkit/* /opt/blobtoolkit/share/licenses/blobtoolkit/

ENV PYTHONDONTWRITEBYTECODE=1

RUN cat > /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh <<'EOF'
#!/bin/sh
set -eu

tmp=$(mktemp -d /tmp/taf-blobtoolkit-smoke.XXXXXXXX)
trap 'rm -rf -- "$tmp"' EXIT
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
    python -c 'import importlib.metadata as md; import blobtools, btk, selenium, pyvirtualdisplay, ujson, yaml; from blobtoolkit_host import host; assert md.version("blobtoolkit") == "4.6.0"; assert md.version("blobtoolkit-host") == "4.6.0"; print(blobtools.__version__)' | grep -Fx "blobtoolkit v${BLOBTOOLKIT_RUNTIME_VERSION}" >/dev/null; \
    test -x /usr/local/bin/blobtoolkit-api; \
    test -x /usr/local/bin/blobtoolkit-viewer; \
    test -x "$(command -v firefox)"; \
    geckodriver --version 2>&1 | grep -iF "geckodriver" >/dev/null; \
    test -x "$(command -v Xvfb)"; \
    /opt/blobtoolkit/share/testdata/blobtoolkit-smoke-blobdir.sh

FROM runtime AS app
# Upstream starts Firefox through Selenium's Chrome Service. Prevent that
# service from passing --enable-chrome-logs to geckodriver. Keep the bundled
# manager available to SIF users, who do not run conda's activation scripts.
ENV SE_OFFLINE=true SE_AVOID_STATS=true CHROME_LOG_FILE=/dev/null
RUN set -eu; \
    manager_dir="$(python -c 'import pathlib, selenium.webdriver.common.selenium_manager as sm; print(pathlib.Path(sm.__file__).parent / "linux-x86_64")')"; \
    test -x /opt/conda/bin/selenium-manager; \
    mkdir -p "$manager_dir"; \
    ln -s /opt/conda/bin/selenium-manager "$manager_dir/selenium-manager"; \
    env -u SE_MANAGER_PATH python -c 'from selenium.webdriver.common.selenium_manager import SeleniumManager; assert SeleniumManager()._get_binary().is_file()'
# Inventory the exact static assets that the pinned Viewer can unpack. Its
# pkg runtime names each extracted file by hashing a latin1 string as UTF-8.
# Recheck the embedded public directory and compression on any Viewer update.
RUN python - <<'PY'
import gzip
import hashlib
import json
from pathlib import Path

exe = Path("/usr/local/bin/blobtoolkit-viewer-linux").read_bytes()
end = exe.rindex(b"(function(process, require, console, EXECPATH_FD, PAYLOAD_POSITION")
index, _ = json.JSONDecoder().raw_decode(exe[exe.index(b'{"0/1/2/', end):].decode())
start = end - max(sum(span) for entry in index.values() for span in entry.values())
assets = {}
for key, entry in index.items():
    if key.startswith("0/1/2/3/6/") and "1" in entry:  # /snapshot/packaged-viewer/src/public
        offset, size = entry["1"]
        data = gzip.decompress(exe[start + offset:start + offset + size])
        name = hashlib.sha256(data.decode("latin1").encode("utf8")).hexdigest()
        assets[name] = [len(data), hashlib.sha256(data).hexdigest()]
assert len(assets) == 98
Path("/opt/blobtoolkit/share/viewer-assets.json").write_text(json.dumps(assets, sort_keys=True))
PY
COPY --chmod=0755 docker/blobtoolkit-serve /usr/local/bin/blobtoolkit-serve
COPY --chmod=0644 docker/check-viewer.py /opt/blobtoolkit/share/testdata/check-viewer.py
RUN blobtoolkit-serve --help | grep -F -- '--host-api-port' >/dev/null
WORKDIR /root

ENV TAFFISH_ENV=TAFFISH
ENV TAFFISH_NAME=blobtoolkit
