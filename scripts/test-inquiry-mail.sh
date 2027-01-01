#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "$0")/.." && pwd)"
CAPTURE="${ROOT}/.tmp-mail-capture.txt"
FAKE_SENDMAIL="${ROOT}/scripts/fake-sendmail.php"
PORT=8765
HOST="127.0.0.1:${PORT}"

rm -f "${CAPTURE}"
: > "${CAPTURE}"

php -d sendmail_path="php ${FAKE_SENDMAIL}" -S "${HOST}" -t "${ROOT}" >/tmp/php-server.log 2>&1 &
SERVER_PID=$!
cleanup() { kill "${SERVER_PID}" 2>/dev/null || true; }
trap cleanup EXIT
sleep 0.5

post() {
  curl -sS -o /tmp/curl-body.txt -w "%{http_code}" -X POST "http://${HOST}/inquiry.php" "$@"
}

echo "=== Valid contact submission ==="
code=$(post -d "form_name=Contact&form_kind=contact&name=Test%20User&email=tester@example.com&inquiry_type=Other&message=Hello&return_url=contact.html&website=")
echo "HTTP ${code}"
head -c 500 "${CAPTURE}"; echo

echo "=== Missing email (expect 400) ==="
code=$(post -d "form_name=Contact&form_kind=contact&name=Test&email=not-an-email&message=Hi&return_url=contact.html")
echo "HTTP ${code}"
cat /tmp/curl-body.txt; echo

echo "=== Honeypot filled (expect 200 redirect, no mail) ==="
before=$(wc -c < "${CAPTURE}")
code=$(post -d "form_name=Contact&form_kind=contact&name=Bot&email=bot@example.com&message=spam&website=http://spam.test&return_url=contact.html")
after=$(wc -c < "${CAPTURE}")
echo "HTTP ${code} capture grew: $((after-before)) bytes"

echo "=== Header injection in name ==="
code=$(post -d "form_name=Contact&form_kind=contact&name=Evil%0D%0ABcc:evil@bad.test&email=injected@example.com&message=Hi&return_url=contact.html")
echo "HTTP ${code}"
tail -c 400 "${CAPTURE}"; echo