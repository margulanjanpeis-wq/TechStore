import http from 'k6/http';
import { check, sleep } from 'k6';
export const options = {
  scenarios: { catalog: { executor: 'per-vu-iterations', vus: __ENV.PROFILE === 'r1' ? 100 : 2, iterations: __ENV.PROFILE === 'r1' ? 2 : 10, maxDuration: '30s' } },
  thresholds: { http_req_duration: ['p(95)<500'], checks: ['rate==1'] }
};
export default function () {
  const r = http.get('http://backend-lab10:8000/api/products');
  check(r, { 'HTTP 200, JSON тізімі': x => x.status === 200 && Array.isArray(x.json()) });
  sleep(0.5);
}
