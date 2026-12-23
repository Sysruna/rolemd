#!/usr/bin/env python3
"""Lightweight zero-framework HTTP API server for rolemd (v1)."""
import argparse
import hashlib
import json
import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlparse

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "tools" / "compiler"))
from compile_role import (
    compile_bundle,
    monotonic_merge,
    parse_md_with_frontmatter,
)


def load_catalog():
    roles = {}
    for rf in sorted((REPO_ROOT / "roles" / "global").rglob("ROLE.md")):
        fm, _ = parse_md_with_frontmatter(rf)
        roles[fm["name"]] = {"path": rf, "fm": fm}

    industries = {}
    for of in sorted((REPO_ROOT / "overlays" / "industries").rglob("*.overlay.md")):
        fm, _ = parse_md_with_frontmatter(of)
        sec = fm.get("taxonomy", {}).get("isic_rev5")
        industries[fm["name"]] = {"path": of, "fm": fm}
        if sec:
            industries[sec.upper()] = {"path": of, "fm": fm}

    jurisdictions = {}
    for of in sorted((REPO_ROOT / "overlays" / "jurisdictions").rglob("*.overlay.md")):
        fm, _ = parse_md_with_frontmatter(of)
        jur = fm.get("taxonomy", {}).get("jurisdiction")
        jurisdictions[fm["name"]] = {"path": of, "fm": fm}
        if jur:
            jurisdictions[jur.upper()] = {"path": of, "fm": fm}

    operations = {}
    for of in sorted((REPO_ROOT / "overlays" / "operations").rglob("*.overlay.md")):
        fm, _ = parse_md_with_frontmatter(of)
        operations[fm["name"]] = {"path": of, "fm": fm}

    return roles, industries, jurisdictions, operations


ROLES, INDUSTRIES, JURISDICTIONS, OPERATIONS = load_catalog()
MAX_BODY_BYTES = 262144
COMPILE_CACHE = {}
RELEASE_TAG = "v1.2.0"


class RoleMDHandler(BaseHTTPRequestHandler):
    def _send_json(self, code: int, payload: dict):
        body = json.dumps(payload, ensure_ascii=False, sort_keys=True).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, format, *args):
        return  # Keep stdout clean for structured logging

    def do_GET(self):
        parsed = urlparse(self.path)
        qs = parse_qs(parsed.query)

        if parsed.path == "/healthz":
            return self._send_json(200, {"ok": True, "status": "alive", "service": "rolemd-api"})
        if parsed.path == "/readyz":
            return self._send_json(200, {"ok": True, "status": "ready", "roles": len(ROLES)})
        if parsed.path == "/.well-known/sysruna-service.json":
            return self._send_json(200, {"service_urn": f"urn:x-sysruna:service:rolemd@{RELEASE_TAG}", "version": RELEASE_TAG, "contracts_version": "0.3.0"})
        if parsed.path == "/v1/health":
            return self._send_json(
                200,
                {
                    "ok": True,
                    "service": "rolemd-api",
                    "release_tag": RELEASE_TAG,
                    "role_count": len(ROLES),
                },
            )

        if parsed.path == "/v1/roles":
            isco_f = qs.get("isco", [None])[0]
            layer_f = qs.get("org_layer", [None])[0]
            risk_f = qs.get("risk_tier", [None])[0]
            items = []
            for slug, entry in sorted(ROLES.items()):
                fm = entry["fm"]
                if isco_f and fm["taxonomy"]["isco_08"] != isco_f:
                    continue
                if layer_f and fm["org_layer"] != layer_f:
                    continue
                if risk_f and fm["risk_tier"] != risk_f:
                    continue
                items.append(
                    {
                        "name": fm["name"],
                        "role_id": fm["role_id"],
                        "isco_08": fm["taxonomy"]["isco_08"],
                        "org_layer": fm["org_layer"],
                        "risk_tier": fm["risk_tier"],
                        "autonomy_level": fm["autonomy_level"],
                        "is_regulated": fm["regulated_profession"]["is_regulated"],
                        "description": fm["description"],
                    }
                )
            return self._send_json(200, {"ok": True, "release_tag": RELEASE_TAG, "count": len(items), "roles": items})

        if parsed.path == "/v1/overlays":
            kind_f = qs.get("kind", [None])[0]
            seen = set()
            items = []
            for src in (INDUSTRIES, JURISDICTIONS, OPERATIONS):
                for entry in src.values():
                    fm = entry["fm"]
                    if fm["overlay_id"] in seen:
                        continue
                    seen.add(fm["overlay_id"])
                    if kind_f == "industry" and fm["kind"] != "industry_overlay":
                        continue
                    if kind_f == "jurisdiction" and fm["kind"] != "jurisdiction_overlay":
                        continue
                    if kind_f == "operations" and fm["kind"] != "operations_overlay":
                        continue
                    items.append(
                        {
                            "name": fm["name"],
                            "overlay_id": fm["overlay_id"],
                            "kind": fm["kind"],
                            "taxonomy": fm["taxonomy"],
                            "risk_tier_min": fm["risk_tier_min"],
                            "autonomy_level_max": fm["autonomy_level_max"],
                        }
                    )
            items.sort(key=lambda x: x["overlay_id"])
            return self._send_json(200, {"ok": True, "count": len(items), "overlays": items})

        return self._send_json(404, {"ok": False, "error": "not_found"})

    def do_POST(self):
        parsed = urlparse(self.path)
        if parsed.path != "/v1/compile":
            return self._send_json(404, {"ok": False, "error": "not_found"})

        try:
            length = int(self.headers.get("Content-Length", "0"))
        if length > MAX_BODY_BYTES:
            return self._send_json(413, {"type": "urn:x-sysruna:problem:payload-too-large", "title": "Payload Too Large", "status": 413, "retryable": False})
            req_body = json.loads(self.rfile.read(length).decode("utf-8"))
        except Exception:
            return self._send_json(400, {"ok": False, "error": "invalid_json"})

        role_key = req_body.get("role")
        if not role_key or role_key not in ROLES:
            return self._send_json(400, {"ok": False, "error": "unknown_role", "available": sorted(ROLES.keys())})

        ind_key = req_body.get("industry")
        ind_path = None
        if ind_key:
            ind_entry = INDUSTRIES.get(ind_key) or INDUSTRIES.get(str(ind_key).upper())
            if not ind_entry:
                return self._send_json(400, {"ok": False, "error": "unknown_industry"})
            ind_path = ind_entry["path"]

        jur_key = req_body.get("jurisdiction")
        jur_path = None
        if jur_key:
            jur_entry = JURISDICTIONS.get(jur_key) or JURISDICTIONS.get(str(jur_key).upper())
            if not jur_entry:
                return self._send_json(400, {"ok": False, "error": "unknown_jurisdiction"})
            jur_path = jur_entry["path"]

        ops_key = req_body.get("operations")
        if ops_key is None:
            ops_keys = []
        elif isinstance(ops_key, str):
            ops_keys = [ops_key]
        elif isinstance(ops_key, list):
            ops_keys = [str(k) for k in ops_key]
        else:
            return self._send_json(400, {"ok": False, "error": "invalid_operations"})
        ops_paths = []
        for key in ops_keys:
            ops_entry = OPERATIONS.get(key)
            if not ops_entry:
                return self._send_json(400, {"ok": False, "error": "unknown_operation_overlay", "key": key})
            ops_paths.append(ops_entry["path"])

        fmt = req_body.get("format", "rolemd")
        if fmt not in ("rolemd", "skillmd"):
            return self._send_json(400, {"ok": False, "error": "invalid_format"})

        role_path = ROLES[role_key]["path"]
        base_fm, _ = parse_md_with_frontmatter(role_path)
        overlays = [parse_md_with_frontmatter(p) for p in (ind_path, jur_path) if p]
        applied_overlays = [parse_md_with_frontmatter(p) for p in ops_paths]
        merged_fm = monotonic_merge(base_fm, overlays + applied_overlays)
        compiled_md = compile_bundle(role_path, ind_path, jur_path, fmt, ops_paths)
        cache_key = "sha256:" + hashlib.sha256(compiled_md.encode("utf-8")).hexdigest()

        return self._send_json(
            200,
            {
                "ok": True,
                "release_tag": RELEASE_TAG,
                "format": fmt,
                "cache_key": cache_key,
                "role_digest": cache_key,
                "intent_tags": sorted(set(str(t) for t in (merged_fm.get("taxonomy", {}).get("tags") or [merged_fm.get("name", role_key)]))),
                "forbidden_actions": list((merged_fm.get("policies") or {}).get("forbidden_actions") or (merged_fm.get("guardrails") or {}).get("forbid") or []),
                "role_id": merged_fm["role_id"],
                "risk_tier": merged_fm["risk_tier"],
                "autonomy_level": merged_fm["autonomy_level"],
                "policies": merged_fm["policies"],
                "disclaimers_required": merged_fm["disclaimers_required"],
                "compiled_markdown": compiled_md,
            },
        )


def main():
    ap = argparse.ArgumentParser(description="Run lightweight rolemd HTTP API server.")
    ap.add_argument("--host", default="127.0.0.1")
    ap.add_argument("--port", type=int, default=8787)
    args = ap.parse_args()
    srv = ThreadingHTTPServer((args.host, args.port), RoleMDHandler)
    print(f"rolemd API listening on http://{args.host}:{args.port} ({len(ROLES)} roles)")
    srv.serve_forever()


if __name__ == "__main__":
    main()
