"""Simulated metrics for demo Linux hosts — no SSH (PRD §5)."""

import hashlib
import random
import time


def get_mock_metrics(server_id: str) -> dict:
    seed = int(hashlib.sha256(server_id.encode()).hexdigest()[:8], 16)
    rng = random.Random(seed + int(time.time()) // 5)

    cpu_percent = round(rng.uniform(8, 75), 1)
    memory_total_gb = 16.0
    memory_percent = round(rng.uniform(25, 82), 1)
    memory_used_gb = round(memory_total_gb * memory_percent / 100, 2)

    return {
        "cpu_percent": cpu_percent,
        "memory_used_gb": memory_used_gb,
        "memory_total_gb": memory_total_gb,
        "memory_percent": memory_percent,
        "network_in_mbps": round(rng.uniform(0.1, 120), 2),
        "network_out_mbps": round(rng.uniform(0.1, 80), 2),
        "ports": [22, 80, 443],
        "source": "mock",
    }