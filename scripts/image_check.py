# SPDX-License-Identifier: Apache-2.0
"""Builds the docs image and runs it as hardened as a user can.

The check fails when the image has a shell, runs as root, lacks a label, does not start
with a read-only file system, all capabilities dropped and no network, does not answer
its health check, or does not stop with exit code 0 on SIGTERM. A second run publishes
the port on the loopback address and reads real answers: the start page, the values that the
environment of the container sets, the security headers and `/healthz`.

The image starts from the base image that its Containerfile pins. The check builds from the
root of the repository.

Usage:
    python scripts/image_check.py [--engine podman]
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import time
import urllib.error
import urllib.request
from collections.abc import Mapping, Sequence
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
IMAGE = "localhost/skills-ostendorf-cloud-docs:check"
# The page that the published run is asked for.
PAGE = "/getting-started/what-it-is"
EXAMPLE_ENV: Mapping[str, str] = {
    "STATIC_SERVER_PUBLIC_URL": "https://example.com",
    "STATIC_SERVER_VAR_IMPRINT_URL": "https://legal.example.com/imprint",
    "STATIC_SERVER_VAR_PRIVACY_URL": "https://legal.example.com/privacy",
}
REQUIRED_LABELS = (
    "org.opencontainers.image.title",
    "org.opencontainers.image.source",
    "org.opencontainers.image.licenses",
    "org.opencontainers.image.version",
    "org.opencontainers.image.revision",
)
HEALTH_WAIT_SECONDS = 20


def build_command(engine: str) -> list[str]:
    """The build of the docs image, from the root of the repository."""
    return [engine, "build", "--file", "build/docs/Containerfile", "--tag", IMAGE, "."]


def hardened_run_command(
    engine: str, container: str, image: str, env: Mapping[str, str], publish: bool
) -> list[str]:
    """Runs an image detached, read-only, without capabilities; without network unless published."""
    command = [
        engine, "run", "--detach", "--name", container, "--read-only", "--read-only-tmpfs=false",
        "--cap-drop=ALL", "--security-opt=no-new-privileges",
    ]  # fmt: skip
    command += ["--publish", "127.0.0.1::3000"] if publish else ["--network=none"]
    for key, value in sorted(env.items()):
        command += ["--env", f"{key}={value}"]
    return [*command, image]


def image_findings(config: Mapping[str, object]) -> list[str]:
    """Findings in the configuration of an image, as `podman image inspect` shows it."""
    findings = []
    if config.get("User") != "65532:65532":
        findings.append(f"the image runs as {config.get('User')!r}, want '65532:65532'")
    if config.get("Entrypoint") != ["/static-server"]:
        findings.append(f"the entrypoint is {config.get('Entrypoint')!r}, want ['/static-server']")
    labels = config.get("Labels") or {}
    if not isinstance(labels, dict):
        return [*findings, "Labels is not an object"]
    findings += [f"the label {name} is missing" for name in REQUIRED_LABELS if not labels.get(name)]
    return findings


def config_findings(inspect: Mapping[str, object]) -> list[str]:
    """Findings in the `Config` of what `podman image inspect` shows."""
    config = inspect.get("Config")
    if not isinstance(config, dict):
        return ["Config is not an object"]
    return image_findings(config)


def container_findings(inspect: Mapping[str, object], isolated: bool) -> list[str]:
    """Findings in the way a container was started. Dropped capabilities leave none in the sets."""
    host = inspect.get("HostConfig")
    if not isinstance(host, dict):
        return ["HostConfig is not an object"]
    findings = []
    if host.get("ReadonlyRootfs") is not True:
        findings.append("the root file system is writable")
    if inspect.get("EffectiveCaps") or inspect.get("BoundingCaps"):
        findings.append("the container holds capabilities")
    if "no-new-privileges" not in [
        str(option).split(":")[0] for option in host.get("SecurityOpt") or []
    ]:
        findings.append("the container may gain privileges")
    if isolated and host.get("NetworkMode") != "none":
        findings.append(f"the network mode is {host.get('NetworkMode')!r}, want 'none'")
    return findings


def header_findings(headers: Mapping[str, str]) -> list[str]:
    """Findings in the headers of an answer."""
    lowered = {key.lower(): value for key, value in headers.items()}
    findings = []
    policy = lowered.get("content-security-policy", "")
    for want in ("default-src 'self'", "object-src 'none'", "frame-ancestors 'none'"):
        if want not in policy:
            findings.append(f"the policy lacks {want}")
    # 'wasm-unsafe-eval' allows WebAssembly and never the evaluation of text.
    checked = policy.replace("wasm-unsafe-eval", "")
    if "unsafe-inline" in checked or "unsafe-eval" in checked:
        findings.append("the policy allows unsafe code")
    for name, want in (
        ("x-content-type-options", "nosniff"),
        ("referrer-policy", "same-origin"),
        ("cross-origin-opener-policy", "same-origin"),
    ):
        if lowered.get(name) != want:
            findings.append(f"{name} is {lowered.get(name)!r}, want {want!r}")
    return findings


def run(command: Sequence[str], check: bool = True) -> subprocess.CompletedProcess[str]:
    """Runs a command in the repository and returns its output."""
    print("+", " ".join(command), flush=True)
    result = subprocess.run(list(command), cwd=ROOT, check=False, text=True, capture_output=True)
    if check and result.returncode != 0:
        raise RuntimeError(f"{command[0]} failed ({result.returncode}): {result.stderr.strip()}")
    return result


def inspect_json(engine: str, kind: str, name: str) -> dict[str, object]:
    command = [engine, kind, "inspect", name]
    data = json.loads(run(command).stdout)
    if not isinstance(data, list) or not data or not isinstance(data[0], dict):
        raise RuntimeError(f"{' '.join(command)} returned no list of objects")
    return data[0]


def wait_healthy(engine: str, container: str) -> None:
    """Polls the health command of the binary inside the container."""
    deadline = time.monotonic() + HEALTH_WAIT_SECONDS
    while time.monotonic() < deadline:
        if (
            run(
                [engine, "exec", container, "/static-server", "healthcheck"], check=False
            ).returncode
            == 0
        ):
            return
        time.sleep(0.5)
    logs = run([engine, "logs", container], check=False)
    raise RuntimeError(
        f"{container} is not healthy after {HEALTH_WAIT_SECONDS}s\n{logs.stdout}{logs.stderr}"
    )


def fetch(url: str, method: str = "GET") -> tuple[int, dict[str, str], str]:
    request = urllib.request.Request(url, method=method)  # noqa: S310 - the loopback port of the own container
    try:
        with urllib.request.urlopen(request, timeout=5) as response:  # noqa: S310 - the loopback port of the own container
            return response.status, dict(response.headers), response.read().decode()
    except urllib.error.HTTPError as error:
        return error.code, dict(error.headers), error.read().decode()


def published_address(engine: str, container: str) -> str:
    return run([engine, "port", container, "3000/tcp"]).stdout.split()[0]


def stop_and_check_exit(engine: str, container: str) -> list[str]:
    run([engine, "stop", "--time", "15", container])
    state = inspect_json(engine, "container", container).get("State")
    if not isinstance(state, dict):
        return [f"{container}: State is not an object"]
    return (
        []
        if state.get("ExitCode") == 0
        else [f"{container} exited with {state.get('ExitCode')} on SIGTERM"]
    )


def asset_paths(body: str) -> dict[str, str]:
    """The path of the favicon and of the first `_nuxt` asset that a page links, when it has one."""
    found: dict[str, str] = {}
    icon = re.search(r'<link[^>]*rel="icon"[^>]*href="([^"]+)"', body)
    if icon:
        found["favicon"] = icon.group(1)
    asset = re.search(r'(?:href|src)="(/[^"]*_nuxt/[^"]+)"', body)
    if asset:
        found["_nuxt asset"] = asset.group(1)
    return found


def asset_findings(body: str, base: str) -> list[str]:
    """Findings when the favicon or a `_nuxt` asset of a page is not served."""
    found = asset_paths(body)
    findings = []
    for label in ("favicon", "_nuxt asset"):
        path = found.get(label)
        if path is None:
            findings.append(f"the start page links no {label}")
        elif not path.startswith("/") or fetch(base + path)[0] != 200:
            findings.append(f"the {label} {path} is not served")
    return findings


def page_findings(body: str) -> list[str]:
    """Findings when the start page lacks a value that the environment sets."""
    findings = []
    if "__ss_" in body:
        findings.append("the start page still has a placeholder")
    public = EXAMPLE_ENV["STATIC_SERVER_PUBLIC_URL"]
    if f'rel="canonical" href="{public}' not in body:
        findings.append(f"the canonical link does not carry {public}")
    for key in ("STATIC_SERVER_VAR_IMPRINT_URL", "STATIC_SERVER_VAR_PRIVACY_URL"):
        if EXAMPLE_ENV[key] not in body:
            findings.append(f"the start page lacks the link of {key}")
    return findings


def check_published(engine: str, container: str) -> list[str]:
    """Reads real answers from a container that publishes its port."""
    base = f"http://{published_address(engine, container)}"
    findings = []
    status, headers, body = fetch(base + PAGE)
    if status != 200:
        findings.append(f"the start page answers {status}")
    findings += header_findings(headers)
    findings += page_findings(body)
    findings += asset_findings(body, base)
    if fetch(base + "/healthz")[0] != 200:
        findings.append("/healthz does not answer 200")
    if fetch(base + "/.env")[0] != 404:
        findings.append("a dot file does not answer 404")
    if fetch(base + "/", "POST")[0] != 405:
        findings.append("POST does not answer 405")
    return findings


def check_image(engine: str) -> list[str]:
    """Runs the image without network and then with a published port."""
    findings = config_findings(inspect_json(engine, "image", IMAGE))
    shell = run(
        [engine, "run", "--rm", "--entrypoint", "/bin/sh", IMAGE, "-c", "true"], check=False
    )
    if shell.returncode == 0:
        findings.append("the image has a shell")
    for publish in (False, True):
        state = "published" if publish else "isolated"
        container = f"skills-ostendorf-cloud-check-{state}"
        run([engine, "rm", "--force", container], check=False)
        try:
            run(hardened_run_command(engine, container, IMAGE, EXAMPLE_ENV, publish))
            wait_healthy(engine, container)
            findings += container_findings(
                inspect_json(engine, "container", container), not publish
            )
            if publish:
                findings += check_published(engine, container)
            findings += stop_and_check_exit(engine, container)
        finally:
            run([engine, "rm", "--force", container], check=False)
    return findings


def main(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default="podman")
    args = parser.parse_args(argv)
    run(build_command(args.engine))
    findings = check_image(args.engine)
    for finding in findings:
        print(f"image check: {finding}", file=sys.stderr)
    print("image check:", "failed" if findings else "ok")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
