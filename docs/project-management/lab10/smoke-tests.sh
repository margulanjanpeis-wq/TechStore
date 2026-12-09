#!/bin/sh
set -eu
for attempt in $(seq 1 30); do
    if docker exec techstore-backend-lab10 python -c '
import json
from urllib.request import urlopen
for path in ("/health", "/docs", "/api/products"):
    with urlopen("http://localhost:8000" + path, timeout=3) as response:
        assert response.status == 200
        if path == "/health":
            assert json.load(response)["status"] == "healthy"
        print(f"Backend {path}: HTTP {response.status}")
' && docker exec techstore-frontend-lab10 node -e '
fetch("http://127.0.0.1:5173/", {signal: AbortSignal.timeout(3000)})
  .then(r => { console.log("Frontend /: HTTP", r.status); process.exitCode = r.status === 200 ? 0 : 1; })
  .catch(() => process.exit(1))'; then
        exit 0
    fi
    sleep 2
done
exit 1
