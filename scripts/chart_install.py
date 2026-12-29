# SPDX-License-Identifier: Apache-2.0
"""Installs the chart into a throwaway k3s cluster with the images built from this tree.

It builds the docs image, starts k3s in a privileged container with its NetworkPolicy controller
on, imports the image, and installs the chart with a host and with the NetworkPolicy of the chart
on. It waits until the pods are ready, runs `helm test`, and requests the pages of the site
through its Service from a pod of an allowed namespace. The cluster has no ingress controller, so
a request goes to the Service. The pages must carry the public address and the legal links of
the values. The client also reads the request counter from the metrics Service. Both Services
must refuse a pod of another namespace. The release is then upgraded and tested
again. The cluster is deleted at the end, also after a failure.

Usage:
    python scripts/chart_install.py [--engine podman]
"""

from __future__ import annotations

import argparse
import json
import os
import re
import socket
import subprocess
import sys
import tempfile
import time
from collections.abc import Callable, Sequence
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CHART = ROOT / "charts" / "skills-ostendorf-cloud"
CLUSTER = "skills-ostendorf-cloud-ci"
NAMESPACE = "skills-ostendorf-cloud"
RELEASE = "docs"
SITE = "localhost/skills-ostendorf-cloud-docs:local"
K3S_IMAGE = "docker.io/rancher/k3s:v1.37.4-k3s1@sha256:df13d70f3ae9f8b4fc60516ef6c78d6f7da7367e41016611ed9a7f2e9b804f9a"  # noqa: E501 - an image reference with its digest
# The namespace of the allowed client, and the namespace of a pod that the policy must refuse.
CLIENT_NAMESPACE = "skills-ostendorf-cloud-client"
OTHER_NAMESPACE = "skills-ostendorf-cloud-other"


@dataclass(frozen=True)
class Expectation:
    """A request to a Service and the text that the answer must hold."""

    path: str
    contains: str


# The path below the Service, then the text that proves the page carries the address and the legal
# links of the values.
PAGE = "/de-DE/getting-started/what-it-is/"
LAYOUTS: dict[str, tuple[str, list[Expectation]]] = {
    "host": (
        "host-values.yaml",
        [
            Expectation(
                PAGE,
                'rel="canonical" href="https://docs.example.com/de-DE/getting-started/what-it-is',
            ),
            Expectation(PAGE, "https://example.com/imprint"),
            Expectation(PAGE, "https://example.com/privacy"),
            Expectation("/robots.txt", "Sitemap: https://docs.example.com/sitemap_index.xml"),
        ],
    ),
}


def build_commands(engine: str) -> list[list[str]]:
    """The build of the image, on the base image that its Containerfile pins."""
    return [[engine, "build", "-f", "build/docs/Containerfile", "-t", SITE, "."]]


def install_command(values_file: str) -> list[str]:
    """The helm install of one layout, with the local images and no pull."""
    command = [
        "helm", "upgrade", "--install", RELEASE, str(CHART), "--namespace", NAMESPACE,
        "--create-namespace", "--wait", "--wait-for-jobs", "--rollback-on-failure",
        "--timeout", "180s",
        "--values", str(CHART / "ci" / values_file),
    ]  # fmt: skip
    # The cluster has no Gateway API CRDs. The HTTPRoutes are checked by the unit tests and by
    # kubeconform with the schemas of the CRDs.
    command += ["--set", "httpRouteEnabled=false"]
    # The policy is on in every layout, and only the client namespace may reach the Services.
    labels = {"kubernetes.io/metadata.name": CLIENT_NAMESPACE}
    source = {"namespaceSelector": {"matchLabels": labels}}
    peers = json.dumps([source], separators=(",", ":"))
    command += [
        "--set", "networkPolicyEnabled=true",
        "--set", "metricsEnabled=true",
        "--set-json", f"networkPolicyIngressFrom={peers}",
        "--set-json", f"networkPolicyMetricsFrom={peers}",
    ]  # fmt: skip
    repository, _, tag = SITE.rpartition(":")
    command += [
        "--set", f"imageRepository={repository}",
        "--set", f"imageTag={tag}",
        "--set", "imagePullPolicy=Never",
    ]  # fmt: skip
    return command


def service_name() -> str:
    return f"{RELEASE}-skills-ostendorf-cloud"


def diagnostic_commands(namespace: str) -> list[list[str]]:
    """What to print when `helm test` fails: the pods, their description with the events, the logs
    of every container and the events of the namespace."""
    base = ["kubectl", "--namespace", namespace]
    return [
        [*base, "get", "pods", "--output", "wide"],
        [*base, "describe", "pods"],
        [*base, "logs", "--selector", "app.kubernetes.io/instance=" + RELEASE,
         "--all-containers", "--prefix", "--ignore-errors", "--tail", "100"],
        [*base, "get", "events", "--sort-by", ".lastTimestamp"],
    ]  # fmt: skip


def diagnose() -> None:
    """Prints the state of the cluster. A command that fails is skipped."""
    for command in diagnostic_commands(NAMESPACE):
        print("== diagnosis:", " ".join(command), flush=True)
        print(run(command, check=False), flush=True)


def missing(expectations: Sequence[Expectation], answers: dict[Expectation, str]) -> list[str]:
    """The expectations that an answer does not meet."""
    return [
        f"{e.path}: the answer does not hold {e.contains!r}"
        for e in expectations
        if e.contains not in answers.get(e, "")
    ]


def run(command: Sequence[str], check: bool = True) -> str:
    print("+", " ".join(command), flush=True)
    result = subprocess.run(  # noqa: S603
        list(command),
        cwd=ROOT,
        check=False,
        text=True,
        capture_output=True,
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"{command[0]} failed: {result.stdout}{result.stderr}")
    return result.stdout


def free_port() -> int:
    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        return int(sock.getsockname()[1])


def retry(command: Sequence[str], timeout: float = 120, until: Callable[[str], bool] = bool) -> str:
    """Runs a command until it succeeds and its output satisfies `until`. After the timeout it
    raises the last error, or says that the output never satisfied `until`."""
    deadline = time.monotonic() + timeout
    while True:
        try:
            output = run(command)
            if until(output.strip()):
                return output
            error = RuntimeError(f"{command[0]} gave no usable output: {output!r}")
        except RuntimeError as caught:
            error = caught
        if time.monotonic() > deadline:
            raise error
        time.sleep(2)


def cluster_command(engine: str, port: int) -> list[str]:
    """The container of k3s. It keeps the NetworkPolicy controller, and leaves out what the test
    does not need. The API answers on the loopback address only."""
    return [
        engine, "run", "--detach", "--name", CLUSTER, "--privileged",
        "--tmpfs", "/run", "--tmpfs", "/var/run",
        "--publish", f"127.0.0.1:{port}:6443", K3S_IMAGE,
        "server", "--disable", "traefik", "--disable", "servicelb",
        "--disable", "metrics-server", "--tls-san", "127.0.0.1",
    ]  # fmt: skip


def test_image() -> str:
    """The image of the client pods: the image of `helm test`, pinned in values.yaml."""
    values = (CHART / "values.yaml").read_text()
    block = re.search(r"^testImage:\n((?:[ \t]+.*\n|\n)+)", values, re.M)
    if block is None:
        raise RuntimeError("values.yaml has no testImage")

    def field(name: str) -> str:
        found = re.search(rf'^\s+{name}: "?([^"\s]+)"?\s*$', block.group(1), re.M)
        if found is None:
            raise RuntimeError(f"testImage.{name} is missing in values.yaml")
        return found.group(1)

    return f"{field('repository')}:{field('tag')}@{field('digest')}"


def start_cluster(engine: str, kubeconfig: Path) -> None:
    """Starts k3s and writes a kubeconfig that points at the published port."""
    port = free_port()
    run([engine, "rm", "--force", CLUSTER], check=False)
    run(cluster_command(engine, port))
    config = retry([engine, "exec", CLUSTER, "cat", "/etc/rancher/k3s/k3s.yaml"])
    kubeconfig.write_text(config.replace("https://127.0.0.1:6443", f"https://127.0.0.1:{port}"))
    kubeconfig.chmod(0o600)
    os.environ["KUBECONFIG"] = str(kubeconfig)
    # k3s writes the kubeconfig before the node registers and before CoreDNS exists, and a wait
    # on a missing object fails at once. So wait until they exist, then wait until they are ready.
    # `kubectl get node` exits 0 with no output while no node exists, so look at the output.
    retry(["kubectl", "get", "node", "--no-headers"])
    retry(["kubectl", "--namespace", "kube-system", "get", "deployment/coredns"])
    run(["kubectl", "wait", "--for=condition=Ready", "node", "--all", "--timeout", "120s"])
    run([
        "kubectl", "--namespace", "kube-system", "rollout", "status", "deployment/coredns",
        "--timeout", "120s",
    ])  # fmt: skip


def load_image(engine: str, image: str) -> None:
    """Imports an image into the containerd of k3s, through a pipe from `<engine> save`."""
    save = [engine, "save", image]
    load = [engine, "exec", "--interactive", CLUSTER, "ctr", "--namespace", "k8s.io",
            "images", "import", "-"]  # fmt: skip
    print("+", " ".join(save), "|", " ".join(load), flush=True)
    with subprocess.Popen(save, cwd=ROOT, stdout=subprocess.PIPE) as saver:  # noqa: S603
        loaded = subprocess.run(  # noqa: S603
            load, cwd=ROOT, check=False, stdin=saver.stdout, capture_output=True, text=True
        )
        if saver.stdout is not None:
            saver.stdout.close()
    if saver.returncode != 0 or loaded.returncode != 0:
        raise RuntimeError(f"importing {image} failed: {loaded.stdout}{loaded.stderr}")


def load_images(engine: str) -> None:
    load_image(engine, SITE)
    listed = run([engine, "exec", CLUSTER, "ctr", "--namespace", "k8s.io", "images", "list",
                  "--quiet"])  # fmt: skip
    if SITE not in listed.split():
        raise RuntimeError(f"the cluster does not list {SITE} after the import:\n{listed}")


def client_pod_commands(namespace: str) -> list[list[str]]:
    """Creates a namespace with a pod that holds `curl` and waits."""
    return [
        ["kubectl", "create", "namespace", namespace],
        # The service account is created a moment after the namespace, and a pod needs it.
        ["kubectl", "--namespace", namespace, "wait", "--for=create", "serviceaccount/default",
         "--timeout", "60s"],
        ["kubectl", "--namespace", namespace, "run", "client", "--image", test_image(),
         "--restart=Never", "--command", "--", "sleep", "3600"],
        ["kubectl", "--namespace", namespace, "wait", "--for=condition=Ready", "pod/client",
         "--timeout", "120s"],
    ]  # fmt: skip


def create_clients() -> None:
    for namespace in (CLIENT_NAMESPACE, OTHER_NAMESPACE):
        for command in client_pod_commands(namespace):
            run(command)


def service_url(path: str) -> str:
    return f"http://{service_name()}.{NAMESPACE}.svc:3000{path}"


def fetch(namespace: str, url: str) -> str:
    """The body of an answer to a request from the client pod of a namespace. Unlike a
    port-forward, which goes through the kubelet, a request from a pod meets the NetworkPolicy."""
    response = run([
        "kubectl", "--namespace", namespace, "exec", "client", "--", "curl", "--silent",
        "--show-error", "--fail", "--max-time", "5", "--retry", "10", "--retry-delay", "2",
        "--retry-all-errors", "--write-out", "\n%{http_code}", url,
    ])  # fmt: skip
    body, _, status = response.rpartition("\n")
    if status != "200":
        raise RuntimeError(f"{url} returned HTTP {status}")
    return body


def check_policy(name: str, url: str) -> list[str]:
    """A pod of another namespace must not reach the Service."""
    try:
        run([
            "kubectl", "--namespace", OTHER_NAMESPACE, "exec", "client", "--", "curl",
            "--silent", "--max-time", "5", url,
        ])  # fmt: skip
    except RuntimeError as error:
        # curl exits with 7 when the connection is refused and with 28 on a timeout, which
        # is how a policy drops packets. Any other failure is a broken test, not a refusal.
        if not re.search(r"exit code (7|28)\b", str(error)):
            raise
        print(f"{name} policy: {OTHER_NAMESPACE} is refused, as it must")
        return []
    return [f"{name} policy: a pod of {OTHER_NAMESPACE} reached {url}"]


def check_metrics(name: str) -> list[str]:
    """The allowed client must see a request counter before we test the denied client."""
    url = f"http://{service_name()}-metrics.{NAMESPACE}.svc:9091/metrics"
    body = fetch(CLIENT_NAMESPACE, url)
    if not re.search(r"^static_server_http_requests_total\{[^}\n]+\} [0-9]+$", body, re.M):
        return [f"{name}: {url} returned no request counter samples"]
    return check_policy(f"{name} metrics", url)


def install(values: str) -> None:
    """Installs or upgrades a layout. A failure prints the state of the cluster."""
    try:
        run(install_command(values))
    except RuntimeError:
        diagnose()
        raise


def helm_test(timeout: str = "120s") -> None:
    try:
        run(["helm", "test", RELEASE, "--namespace", NAMESPACE, "--timeout", timeout, "--logs"])
    except RuntimeError:
        diagnose()
        raise


def check_layout(name: str) -> list[str]:
    values, expectations = LAYOUTS[name]
    install(values)
    helm_test()
    answers: dict[Expectation, str] = {}
    for expectation in expectations:
        answers[expectation] = fetch(CLIENT_NAMESPACE, service_url(expectation.path))
    findings = [f"{name}: {finding}" for finding in missing(expectations, answers)]
    findings += check_policy(name, service_url("/healthz"))
    findings += check_metrics(name)
    install(values)  # the upgrade
    helm_test()
    run(["helm", "uninstall", RELEASE, "--namespace", NAMESPACE, "--wait"])
    return findings


WRONG_PORT = 3999


def break_service_command() -> list[str]:
    """Points the Service at a port where nothing listens."""
    ports = [{"name": "http", "port": 3000, "protocol": "TCP", "targetPort": WRONG_PORT}]
    patch = json.dumps({"spec": {"ports": ports}}, separators=(",", ":"))
    return [
        "kubectl", "--namespace", NAMESPACE, "patch", "service", service_name(),
        "--type", "merge", "--patch", patch,
    ]  # fmt: skip


def check_negative() -> list[str]:
    """The test must fail when a Service points nowhere, or it proves nothing."""
    values, _ = LAYOUTS["host"]
    install(values)
    run(break_service_command())
    findings: list[str] = []
    try:
        run(["helm", "test", RELEASE, "--namespace", NAMESPACE, "--timeout", "180s", "--logs"])
        findings.append("negative: helm test passed although the Service points nowhere")
    except RuntimeError as error:
        print(f"negative: helm test failed as it must:\n{error}")
    run(["helm", "uninstall", RELEASE, "--namespace", NAMESPACE, "--wait"])
    return findings


def main(argv: Sequence[str]) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", default="podman")
    args = parser.parse_args(argv)
    for command in build_commands(args.engine):
        run(command)
    findings: list[str] = []
    try:
        with tempfile.TemporaryDirectory() as tmp:
            start_cluster(args.engine, Path(tmp) / "kubeconfig")
            load_images(args.engine)
            create_clients()
            for layout in LAYOUTS:
                findings += check_layout(layout)
            findings += check_negative()
    finally:
        run([args.engine, "rm", "--force", CLUSTER], check=False)
    for finding in findings:
        print(f"chart install: {finding}", file=sys.stderr)
    print("chart install:", "failed" if findings else "ok")
    return 1 if findings else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
