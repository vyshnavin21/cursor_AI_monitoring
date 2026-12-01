(function () {
    const root = document.getElementById("metricCards");
    if (!root) return;

    const serverId = root.dataset.serverId;
    const intervalSec = parseInt(root.dataset.refreshSeconds || "5", 10);

    const el = (id) => document.getElementById(id);

    function formatMetrics(data) {
        el("metric-cpu").textContent = `${data.cpu_percent}%`;
        el("metric-memory").textContent =
            `${data.memory_used_gb} / ${data.memory_total_gb} GB`;
        if (el("metric-memory-pct")) {
            el("metric-memory-pct").textContent = `${data.memory_percent}% used`;
        }
        el("metric-updated").textContent = `Updated ${new Date().toLocaleTimeString()}`;

        if (el("metric-net-in")) {
            el("metric-net-in").textContent = `${data.network_in_mbps} Mb/s`;
        }
        if (el("metric-net-out")) {
            el("metric-net-out").textContent = `${data.network_out_mbps} Mb/s`;
        }
        if (el("metric-ports") && data.ports) {
            el("metric-ports").innerHTML = data.ports
                .map((p) => `<li><span class="port-num">${p}</span> tcp</li>`)
                .join("");
        }
    }

    async function refresh() {
        try {
            const res = await fetch(`/api/servers/${serverId}/metrics`);
            if (!res.ok) throw new Error("metrics unavailable");
            const data = await res.json();
            formatMetrics(data);
        } catch {
            el("metric-updated").textContent = "Unable to load metrics";
        }
    }

    refresh();
    setInterval(refresh, intervalSec * 1000);
})();