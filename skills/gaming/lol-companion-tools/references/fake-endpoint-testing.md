# Testing against a fake League endpoint

The client only exists during a real match, so build a stand-in: an HTTPS server on the same port that
serves a scripted match in the real payload shape. The app cannot tell the difference, so pre-game →
recording → review can be exercised end to end without waiting for a queue.

## 1. Certificate (the app expects TLS, self-signed is fine)

```bash
mkdir -p .fakecert
openssl req -x509 -newkey rsa:2048 -keyout .fakecert/key.pem -out .fakecert/cert.pem \
  -days 3 -nodes -subj "/CN=127.0.0.1"
```

```python
ctx = ssl.SSLContext(ssl.PROTOCOL_TLS_SERVER)
ctx.load_cert_chain(".fakecert/cert.pem", ".fakecert/key.pem")
httpd = ThreadingHTTPServer(("127.0.0.1", 2999), Handler)
httpd.socket = ctx.wrap_socket(httpd.socket, server_side=True)
```

## 2. Timeline must be wall-clock driven

Advance the simulated match from elapsed time, never from request count:

```python
elapsed = time.time() - self.t0 - self.pre
while state.game_time < 14.0 + elapsed * self.speed:
    state.advance(min(15.0, target - state.game_time))
```

A request-driven clock looks fine in tests and then freezes the moment the client polls slowly — the
symptom is a game clock stuck at the same minute across successive log lines.

Three phases: hold `gameTime` for `pre` seconds (loading screen → pre-game plan), advance at
`--speed` for `live` seconds, then **serve 404** — that is how the app learns the match ended and
switches to its review.

## 3. Serve the payload, not your internal model

Write one `to_payload(state)` that emits the Riot schema exactly (see `live-client-api.md`), including
summoner names in `KillerName`/`VictimName` and **no positions for the enemy team**. That way the test
exercises the real parser, and any parsing assumption you broke shows up immediately.

## 4. Verify, don't assume

- `netstat -ano | grep 127.0.0.1:2999` — look for an **ESTABLISHED pair** (server pid ↔ app pid); a bare
  `LISTENING` line means nobody is polling.
- log `requests` every 10 s: it should climb ~1 per second while the app is open.
- a one-file PyInstaller app shows two processes; zero processes after launch means it died, and the
  proof is a foreground run (`timeout 12 ./dist/App.exe; echo $?` → 124 = still alive).
- before blaming the simulator, check the app is actually running — a closed window produces a perfect
  "server broken" symptom (0 requests for the whole run).

## 5. Keep the simulator out of the product

It lives in `tools/`, takes `--speed/--pre/--live/--total` flags, and is never bundled into the exe.
Running it is safe (loopback only) but it must be stopped before a real match, since it owns port 2999.
