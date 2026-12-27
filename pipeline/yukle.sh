#!/bin/bash
# yukle.sh <dosya.mp4> <bayt> <imzalı URL> : vidiq_video_upload'ın verdiği adrese yükler (200 = tamam); sonra aracı uploadId ile tekrar çağır.
set -eu; F="$1"; N="$2"; U="$3"; [ "$(stat -c %s "$F")" = "$N" ]
X=$(curl -q -sS -m 60 -o /dev/null -D - -X POST -H "x-goog-resumable: start" -H "x-upload-content-type: video/mp4" -H "x-upload-content-length: $N" -H "Content-Length: 0" "$U" | tr -d '\r' | grep -i '^location:' | sed 's/^[^:]*: *//')
[ -n "$X" ] || { echo "adres reddedildi"; exit 1; }
curl -q -sS -m 900 -o /dev/null -w '%{http_code}\n' -X PUT -T "$F" "$X"
