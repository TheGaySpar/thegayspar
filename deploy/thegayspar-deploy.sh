#!/bin/bash
set -euo pipefail
umask 022

dir=/srv/thegayspar
id=$(date -u +%Y%m%d%H%M%S)
new=$dir/releases/$id
mkdir "$new"

ok=0
trap '[ $ok = 1 ] || rm -rf "$new"' EXIT

head -c 50M | tar -xz -C "$new" --no-same-owner --no-same-permissions

if [ ! -f "$new/app.py" ] || [ ! -d "$new/static" ]; then
    echo "need app.py and static/" >&2
    exit 1
fi
if [ -n "$(find "$new" -type l)" ]; then
    echo "no symlinks" >&2
    exit 1
fi
if ! (cd "$new" && timeout 30 python3 -c 'from app import app'); then
    echo "app.py doesn't import, not deploying" >&2
    exit 1
fi

prev=$(readlink -f "$dir/current" || true)

use() {
    ln -sfn "$1" "$dir/current.tmp"
    mv -T "$dir/current.tmp" "$dir/current"
    sudo /usr/bin/systemctl restart thegayspar
}

up() {
    for i in $(seq 10); do
        curl -fs -m 3 -o /dev/null http://127.0.0.1:1337/ && return 0
        sleep 1
    done
    return 1
}

use "$new"
if ! up; then
    echo "site not responding, going back to $(basename "$prev")" >&2
    [ -d "$prev" ] && use "$prev"
    exit 1
fi
ok=1
echo "deployed $id"

ls -1dt "$dir"/releases/*/ | tail -n +6 | xargs -r rm -rf
