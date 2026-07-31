#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later

data.help() {
    cat <<EOF
data.:
  all           : update nashmsearch/sxng_locales.py and nashmsearch/data/*
  traits        : update nashmsearch/data/engine_traits.json & nashmsearch/sxng_locales.py
  useragents    : update nashmsearch/data/useragents.json with the most recent versions of Firefox
  locales       : update nashmsearch/data/locales.json from babel
  currencies    : update nashmsearch/data/currencies.json from wikidata
EOF
}

data.all() {
    (
        set -e

        pyenv.activate
        data.traits
        data.useragents
        data.locales

        build_msg DATA "update nashmsearch/data/osm_keys_tags.json"
        pyenv.cmd python nashmsearch_extra/update/update_osm_keys_tags.py
        build_msg DATA "update nashmsearch/data/ahmia_blacklist.txt"
        python nashmsearch_extra/update/update_ahmia_blacklist.py
        build_msg DATA "update nashmsearch/data/wikidata_units.json"
        python nashmsearch_extra/update/update_wikidata_units.py
        build_msg DATA "update nashmsearch/data/currencies.json"
        python nashmsearch_extra/update/update_currencies.py
        build_msg DATA "update nashmsearch/data/external_bangs.json"
        python nashmsearch_extra/update/update_external_bangs.py
        build_msg DATA "update nashmsearch/data/engine_descriptions.json"
        python nashmsearch_extra/update/update_engine_descriptions.py
    )
}

data.traits() {
    (
        set -e
        pyenv.activate
        build_msg DATA "update nashmsearch/data/engine_traits.json"
        python nashmsearch_extra/update/update_engine_traits.py
        build_msg ENGINES "update nashmsearch/sxng_locales.py"
    )
    dump_return $?
}

data.useragents() {
    build_msg DATA "update nashmsearch/data/useragents.json"
    pyenv.cmd python nashmsearch_extra/update/update_firefox_version.py
    dump_return $?
}

data.locales() {
    (
        set -e
        pyenv.activate
        build_msg DATA "update nashmsearch/data/locales.json"
        python nashmsearch_extra/update/update_locales.py
    )
    dump_return $?
}

data.currencies() {
    (
        set -e
        pyenv.activate
        build_msg DATA "update nashmsearch/data/currencies.json"
        python nashmsearch_extra/update/update_currencies.py
    )
    dump_return $?
}
