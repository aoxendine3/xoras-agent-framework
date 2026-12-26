# XORAS Agentic Environment & Governance Framework

![XORAS Sentry: agent-written code flows through an AST gate; eval, exec, shell=True and leaked keys are stopped, safe code passes into a chain of signed receipts](docs/assets/xoras_banner.svg)

[![PyPI Version](https://img.shields.io/pypi/v/xoras-agent-framework.svg?color=blue)](https://pypi.org/project/xoras-agent-framework/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)
[![CI](https://github.com/aoxendine3/xoras-agent-framework/actions/workflows/xoras_ci.yml/badge.svg)](https://github.com/aoxendine3/xoras-agent-framework/actions/workflows/xoras_ci.yml)

**XORAS Agentic Environment & Governance Framework** is a multi-agent runtime, AST security scanner, lock-free concurrency engine (**MTPO**), and cryptographic provenance platform developed by **XORAS Systems LLC**.

**In one minute:** install it, then scan agent-written code before you run it.

```bash
pip install xoras-agent-framework
xoras scan my_agent_script.py   # exits non-zero if it finds eval/exec, shell=True or leaked secrets
```

Every agent step can also be recorded as a signed trace receipt and chained into a Merkle DAG, so
an audit can show exactly what an agent did and in what order. The examples below run as written
against the PyPI package.

---

## 🌐 Live Verified Proving Grounds

* **🛡️ UPGP v5.0 Proving Ground**: [https://aoxendine3.github.io/upgp-proving-ground/](https://aoxendine3.github.io/upgp-proving-ground/)
* **⚡ MTPO Concurrency Engine**: lock-free concurrency core (private; figures below are from its published receipt)
* **📜 Raw Physical Silicon Receipt**: [docs/benchmarks/MTPO_VERIFICATION_RECEIPT.md](docs/benchmarks/MTPO_VERIFICATION_RECEIPT.md)

---

## Key Features

- **⚡ MTPO Lock-Free Concurrency Engine**: Monotonic Trajectory Pre-Order synchronization (`HexCellRing`) with 128-byte cache-line alignment, sustaining **17.39M ops/sec** with **2.0 µs hot-spot p99 latency** and zero thread deadlocks.
- **🔄 Deterministic 3-Phase Saga Undo**: Reverse speculative agent failures via algebraic inverse rollbacks ($\Delta_B^{-1} \circ \Delta_B \equiv \text{id}$ proved confluent in Z3 `AUFBV`). 128-step swarm rollbacks complete in **0.875 µs on-core CPU time**.
- **📜 Context Lineage Merkle DAG Engine**: Cryptographically anchors every agent deliberation and state transition into content-addressed DAG nodes with dynamic tip-root calculation and zero-state-pollution quarantine (`ContextLineageDAGEngine`).
- **🛡️ AST Static Security Gating (`env-integrity-sentry`)**: Real-time Abstract Syntax Tree parsing and secret scanning that intercepts dangerous code injections (`eval`, `exec`, `subprocess shell=True`) and credential leaks prior to execution.
- **🔏 Cryptographic Trace Receipts (`xoras.evidence.v1`)**: Every agent state transition and tool invocation generates an Ed25519 / HMAC SHA-256 signed JSON-L trace receipt, so any later edit to the audit trail shows up when it is checked.
- **📊 Enterprise SIEM & Log Exporters**: Formatted log streaming plugins for **Datadog**, **Splunk**, **Elasticsearch**, and **Syslog**.
- **⚖️ Compliance checks guided by SOC 2 and ISO 27001** (`SOC2ComplianceAuditor`): reviews trace receipts against controls drawn from those standards and writes a report of what passed and what didn't.

---

## Installation & Quickstart

```bash
pip install xoras-agent-framework
```

### 1. Multi-Agent Concurrency with MTPO HexCell Ring

```python
from xoras import HexCellRing

# Initialize 128-byte cache-aligned lock-free ring
ring = HexCellRing()

# Commit speculative state on Slot 0
committed = ring.execute_saga(slot_idx=0, tx_id=101, new_val=0xBEAF0001)
print("Committed:", committed, "Value:", hex(ring.read(0)))

# Automatic Saga rollback on constraint failure
rolled_back = not ring.execute_saga(slot_idx=0, tx_id=102, new_val=0xDEADBEEF, inject_fault=True)
print("Rolled Back:", rolled_back, "State Preserved:", hex(ring.read(0)))
```

### 2. Immutable Context Lineage Merkle DAG

```python
from xoras import ContextLineageDAGEngine

dag = ContextLineageDAGEngine()

# Commit genesis and child nodes
ok, hash1, _ = dag.commit("genesis", [], {"model": "your-model", "action": "PLAN"})
ok, hash2, _ = dag.commit("step_1", ["genesis"], {"action": "RESEARCH", "data": "retrieved"})

print("Dynamic Merkle Root:", dag.get_dynamic_merkle_root())

# Anti-replay invariant rejects duplicate payloads across unlinked sessions
ok, _, err = dag.commit("replay_attack", [], {"action": "RESEARCH", "data": "retrieved"})
print("Replay Intercepted & Quarantined:", not ok, "Error:", err)
```

### 3. AST Security Scanning CLI

```bash
xoras scan my_agent_script.py
xoras run my_agent_script.py
```

---

## Physical Hardware Verification (Apple Silicon M4)

[![MTPO Concurrency](https://img.shields.io/badge/MTPO-17.39M%20ops%2Fsec-blue.svg)](docs/benchmarks/MTPO_VERIFICATION_RECEIPT.md)
[![Hot-Spot p99](https://img.shields.io/badge/hot--spot%20p99-2.0%20%C2%B5s-emerald.svg)](docs/benchmarks/MTPO_VERIFICATION_RECEIPT.md)

These figures come from the native MTPO engine's published receipt, measured on an Apple Silicon M4.
They describe that engine under the stated workloads; the pure-Python `HexCellRing` shipped in this
package is a reference implementation and is slower:
- **POSIX Shared Memory**: 9.20 MB buffer mapped via `shm_open` + `mmap` with `MAP_SHARED`.
- **Throughput**: 17.39M ops/sec without contention; 7.98M ops/sec sustained in the shared-memory Merkle lattice under concurrent multi-agent writes.
- **Full Swarm Rollback**: 128 speculative steps reverted in **0.875 µs on-core CPU time**.
- **Formal Confluence**: Z3 returns `unsat` in 0.002s for Saga inverse reduction.

See [`VERIFICATION_RECEIPT.md`](docs/benchmarks/MTPO_VERIFICATION_RECEIPT.md) for full physical receipts.

---

## Standards we hold ourselves to

XORAS is not certified under SOC 2, ISO 27001 or any other standard. Certification comes from an
accredited auditor, and we haven't been through one. We use those standards as the bar we build
and test against: every check in this package exists because we tried to break it, fixed what
broke, and kept going until we couldn't break it anymore. The test suite, the release checks and
the CI pipeline are where that work lives, and anyone can run them.

---

## License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.
