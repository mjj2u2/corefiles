#!/bin/bash
# usage: rights_one.sh <id> <page-url>  -> prints id<TAB>ipCode<TAB>hideDownload
s=$(curl -sL --max-time 40 "$2?lang=eng" | sed 's/\\"/"/g')
code=$(printf '%s' "$s" | grep -oE '"ipCode":"[^"]*"' | head -1 | cut -d'"' -f4)
hd=$(printf '%s' "$s" | grep -oE '"hideDownload":(true|false)' | head -1 | cut -d: -f2)
printf '%s\t%s\t%s\n' "$1" "${code:-?}" "${hd:-?}"
