# /// script
# requires-python = ">=3.10"
# dependencies = ["c2pa-python==0.39.1"]
# ///
"""Report creation evidence from the original Grok Build output without changing it."""
import argparse
import json
from pathlib import Path


def inspect_image(path):
    import c2pa

    settings = {"verify": {"remote_manifest_fetch": False, "ocsp_fetch": False}}
    try:
        with (c2pa.Settings.from_dict(settings) as config,
              c2pa.Context(config) as context,
              c2pa.Reader(path, context=context) as reader):
            report = json.loads(reader.json())
    except (c2pa.C2paError, OSError, ValueError) as exc:
        return {**summarize({}), "error": type(exc).__name__}
    return summarize(report)


def summarize(report):
    """Keep signer trust separate from the signed image's integrity."""
    result = dict(integrity_valid=False, signer_trusted=False, created_by=[], signer=None)
    checks = report.get("validation_results", {}).get("activeManifest", {})
    passed = {check["code"] for check in checks.get("success", [])}
    failed = {check["code"] for check in checks.get("failure", [])}
    result["issues"] = sorted(failed)
    if (report.get("validation_state") not in ("Valid", "Trusted")
            or failed - {"signingCredential.untrusted"}
            or not {"claimSignature.validated", "assertion.dataHash.match"} <= passed):
        return result

    active = report.get("manifests", {}).get(report.get("active_manifest"))
    if not active:
        return result
    result["integrity_valid"] = True
    result["signer_trusted"] = report["validation_state"] == "Trusted" and not failed
    result["signer"] = active.get("signature_info", {}).get("common_name")
    for assertion in active.get("assertions", []):
        if assertion["label"] not in ("c2pa.actions", "c2pa.actions.v2"):
            continue
        for action in assertion["data"].get("actions", []):
            agent = action.get("softwareAgent")
            if isinstance(agent, dict):
                agent = agent.get("name")
            if action.get("action") == "c2pa.created" and isinstance(agent, str):
                result["created_by"].append(agent)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("image", type=Path)
    print(json.dumps(inspect_image(parser.parse_args().image)))
