#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Push Actions secrets into a GitHub repo without the gh CLI.

Usage:
    py -3 tools/set-secrets.py --repo owner/name --token ghp_xxx \
        --set NOTION_TOKEN=secret_xxx --set NOTION_DB=xxxx

Needs pynacl:  py -3 -m pip install pynacl
"""
import argparse
import base64
import json
import sys
import urllib.request

from nacl import encoding, public

API = "https://api.github.com"


def api(url, token, method="GET", payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(
        url,
        data=data,
        method=method,
        headers={
            "Authorization": "Bearer " + token,
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
            "Content-Type": "application/json",
            "User-Agent": "dsh-growth-loop/1.0",
        },
    )
    with urllib.request.urlopen(req, timeout=30) as resp:
        raw = resp.read().decode("utf-8")
        return json.loads(raw) if raw else {}


def encrypt(public_key, value):
    key = public.PublicKey(public_key.encode("utf-8"), encoding.Base64Encoder())
    sealed = public.SealedBox(key).encrypt(value.encode("utf-8"))
    return base64.b64encode(sealed).decode("utf-8")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True)
    ap.add_argument("--token", required=True)
    ap.add_argument("--set", action="append", required=True, metavar="NAME=VALUE")
    args = ap.parse_args()

    pk = api("%s/repos/%s/actions/secrets/public-key" % (API, args.repo), args.token)
    for pair in args.set:
        name, _, value = pair.partition("=")
        body = {"encrypted_value": encrypt(pk["key"], value), "key_id": pk["key_id"]}
        api(
            "%s/repos/%s/actions/secrets/%s" % (API, args.repo, name),
            args.token,
            "PUT",
            body,
        )
        print("[ok] %s" % name)


if __name__ == "__main__":
    sys.exit(main())
