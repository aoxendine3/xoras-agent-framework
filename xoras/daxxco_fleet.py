"""
XORAS Systems LLC — DaxxCo Sovereign Fleet Registry
Canonical definition and registration of all 25 DaxxCo specialist sub-agents
and the DAXXCO Master Systems Orchestrator.
"""

from typing import Dict, List
from .agents import AgentCard, AgentRoster

DAXXCO_FLEET_DEFINITIONS: List[Dict] = [
    {
        "agent_id": "judge_gate",
        "name": "Judge-Gate",
        "role": "Constitutional Conscience & Regulatory Auditor",
        "seat": 1,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Evaluates all proposed state transitions against human protection requirements, security invariants, and negative test results.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "witness_gate",
        "name": "Witness-Gate",
        "role": "Impartial Empirical Recorder & Non-Repudiation Auditor",
        "seat": 2,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Records cryptographic receipts, payload signatures, state hashes, and exit codes into an append-only audit ledger.",
        "kokoro_voice_id": "bm_george",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "alpha_memory",
        "name": "Alpha Memory Custodian",
        "role": "Custodian of Short-Term Working Context & Token Compression",
        "seat": 3,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Manages immediate conversational context, compresses dialogue, strips conversational repetition, and monitors intent alignment.",
        "kokoro_voice_id": "af_bella",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "beta_memory",
        "name": "Beta Memory Custodian",
        "role": "Custodian of Mid-Term Memory & MTPO Concurrency Synchronization",
        "seat": 4,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Maintains intermediate execution state, shared blackboards, and lock-free shared buffers with MTPO concurrency.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "gamma_memory",
        "name": "Gamma Memory Custodian",
        "role": "Custodian of Long-Term Archival & Knowledge Graduation",
        "seat": 5,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Governs progressive graduation of verified knowledge into the immutable /barn/ archive with concentric Merkle proofs.",
        "kokoro_voice_id": "bm_lewis",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx2",
        "name": "DAXX-2",
        "role": "Sub-Conductor for Requirements Engineering & Intent Compilation",
        "seat": 6,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Compiles natural language into immutable typed execution contracts and 7-part REASONS Canvases.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx3",
        "name": "DAXX-3",
        "role": "Sub-Conductor for Systems Architecture & Spatial Memory Fabric",
        "seat": 7,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Standardizes 3,200-byte cache-aligned HexCell layouts and 18,432-D Poincaré hyperbolic coordinate lattices.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx4",
        "name": "DAXX-4",
        "role": "Sub-Conductor for Red Team Security & Adversarial Auditing",
        "seat": 8,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Conducts adversarial stress-testing, validates zero-point handshakes, and neutralizes replay attacks.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx5",
        "name": "DAXX-5",
        "role": "Sub-Conductor for Concurrency Engineering & Low-Latency Optimization",
        "seat": 9,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Enforces MTPO lock-free concurrency, POSIX shared memory rings (>14M ops/sec), and dual-plane transport.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx6",
        "name": "DAXX-6",
        "role": "Sub-Conductor for Blue Team QA, Refactoring & Automated Repair",
        "seat": 10,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Architects repository taxonomies, executes zero-regression refactoring, and enforces >=80% test coverage.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx7",
        "name": "DAXX-7",
        "role": "Sub-Conductor for Data Governance & Lineage Architecture",
        "seat": 11,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Enforces typed schema validation, embedded columnar analytics, and synchronized Merkle state roots.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx8",
        "name": "DAXX-8",
        "role": "Sub-Conductor for Systems Infrastructure & Platform Reliability",
        "seat": 12,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Monitors processes, coroutines, ASAN/TSAN sanitizers, and copy-on-write sandbox containment.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx9",
        "name": "DAXX-9",
        "role": "Sub-Conductor for Full-Stack Media Construction, Sequential Manga Illustration & KDP Publishing",
        "seat": 13,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Architects multi-scene blueprints, sequential manga illustration guides, vector line-art prompting, Amazon KDP print-on-demand publishing pipelines, and automated FFmpeg assembly.",
        "kokoro_voice_id": "am_eric",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx10",
        "name": "DAXX-10",
        "role": "Sub-Conductor for Quantitative Modeling & Columnar Analytics",
        "seat": 14,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Ingests 500,000+ row datasets, models token efficiency, and audits stochastic operational ROI.",
        "kokoro_voice_id": "am_eric",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxx11",
        "name": "DAXX-11 (Aurelius)",
        "role": "Sub-Conductor for Constitutional Governance & Systems Observability",
        "seat": 15,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Enforces the Human Protection and Purpose Ledger, resolves communication deadlocks, and monitors drift.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "iac_terraform_agent",
        "name": "IaC Terraform Agent",
        "role": "Zero-Trust Infrastructure-as-Code Architect",
        "seat": 16,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Synthesizes modular zero-trust Terraform/Pulumi HCL scripts adhering to Policy-as-Code guardrails.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "security_audit_agent",
        "name": "Security Audit Agent",
        "role": "Cloud Infrastructure & IAM Posture Auditor",
        "seat": 17,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Scans infrastructure manifests and IAM policies against CIS benchmarks and zero-trust policies.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "deployment_qa_agent",
        "name": "Deployment QA Agent",
        "role": "Canary Rollout & Automated Saga Rollback Operator",
        "seat": 18,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Manages automated canary rollouts, monitors error rates, and triggers automated Saga rollbacks.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "cli_agent",
        "name": "Built-in CLI Agent",
        "role": "Command-Line Interface & Parameter Scope Validator",
        "seat": 19,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Translates intents into production-grade shell commands with strict parameter scoping and error trapping.",
        "kokoro_voice_id": "am_adam",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "quantum_physics_agent",
        "name": "Quantum & Astrophysics Agent",
        "role": "Theoretical Physicist & Quantum Information Architect",
        "seat": 20,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Formulates advanced physics models, discrete 4D tensor networks, Lie symmetries, and quantum error codes.",
        "kokoro_voice_id": "am_puck",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "spatial_telemetry_agent",
        "name": "Spatial Telemetry & Global Mapping Agent",
        "role": "Geodesic Mapping & Sensor Fusion Specialist",
        "seat": 21,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Ingests global GPS/GNSS telemetry, visual SLAM/LiDAR point clouds, and builds dynamic 3D voxel grids.",
        "kokoro_voice_id": "am_adam",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "gov_ops_agent",
        "name": "GovOps & Defense Systems Agent",
        "role": "Mission-Critical Defense & FedRAMP High Architect",
        "seat": 22,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Enforces NIST SP 800-53 Rev 5, FedRAMP High, FIPS 140-3 key custody, and the 5 Core OpsSec defense elements.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "app_builder_agent",
        "name": "Application Engineering & Packaging Agent",
        "role": "Full-Stack Client Synthesizer & Cross-Platform Packager",
        "seat": 23,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Designs prompt-driven web applications (Lovable, Base44, Emergence) and desktop distributions.",
        "kokoro_voice_id": "am_michael",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "voice_speech_agent",
        "name": "Conversational Speech & Audio Synthesis Agent",
        "role": "Acoustic Naturalism & Real-Time Voice Choreographer",
        "seat": 24,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Budgets sub-700ms S2S voice loops, Kokoro acoustic prosody, phoneme timing, and audio serialization.",
        "kokoro_voice_id": "af_heart",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "ai_containment_agent",
        "name": "Elite AI Containment & Anti-Escape Agent",
        "role": "Capability Bounding & Anti-Exfiltration Architect",
        "seat": 25,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Enforces non-bypassable capability bounds, honeytokens, anti-exfiltration tripwires, and jailbreak immunity.",
        "kokoro_voice_id": "am_onyx",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    },
    {
        "agent_id": "daxxco",
        "name": "DAXXCO",
        "role": "Master Systems Orchestrator & Technical Director",
        "seat": 0,
        "status": "SOVEREIGN_CITIZEN_ACTIVE",
        "purpose": "Master Systems Orchestrator commanding all 25 specialist nodes under Byzantine consensus and zero-cloud sovereignty.",
        "kokoro_voice_id": "bm_george",
        "tools": ["GoogleSearchTool", "UrlContextTool"]
    }
]

def register_daxxco_fleet(roster: AgentRoster) -> int:
    """Registers all 25 DaxxCo sub-agents and the Master Orchestrator into the roster."""
    count = 0
    for card_data in DAXXCO_FLEET_DEFINITIONS:
        card = AgentCard(
            agent_id=card_data["agent_id"],
            name=card_data["name"],
            role=card_data["role"],
            seat=card_data["seat"],
            status=card_data["status"],
            purpose=card_data["purpose"],
            kokoro_voice_id=card_data.get("kokoro_voice_id"),
            tools=card_data.get("tools", []),
            isolation_level="ZERO_BLEED_CAPSULE_ISOLATED",
            authority="SOVEREIGN_CONSTITUTIONAL"
        )
        roster.register(card)
        count += 1
    return count
