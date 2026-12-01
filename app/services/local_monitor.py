"""Live CPU and memory for the host running the Flask app (read-only, via psutil)."""

import psutil


def get_live_metrics() -> dict:
    cpu_percent = psutil.cpu_percent(interval=0.2)
    memory = psutil.virtual_memory()
    gb = 1024**3
    return {
        "cpu_percent": round(cpu_percent, 1),
        "memory_used_gb": round(memory.used / gb, 2),
        "memory_total_gb": round(memory.total / gb, 2),
        "memory_percent": round(memory.percent, 1),
        "source": "local",
    }