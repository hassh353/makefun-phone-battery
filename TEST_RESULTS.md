# Test results — phone-battery

All results below are from real local runs on 2026-12-14 (WIB).

## Competition verification (make.fun helper)

- `GET /api/competitions/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/requirements`
  → competition status `open`, `entry_fee: null`.
- `GET /api/competitions/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/quota`
  → `can_submit: true`, `entries_made: 0`, `entry_fee: null`.

## Kit verification

- Downloaded `https://make.fun/c/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/kit`
  into `kits/phone-battery/` and extracted it.
- sha256 of local `kit.json`:
  `6229b9215926dc0603b44a028869f3877d7a502af4b79aafffaa687816126e3f`
  — identical to sha256 of the server response from
  `https://make.fun/api/competitions/u-hamsyh-what-your-phone-battery-really-thinks-of-you-e6ba9db1/kit?format=json`.
- sha256 of `cli/makefun.mjs`:
  `8d51a5831e8e852c63e65d462d5760c7fc2b160660d277a549bc2f1b690a5aaf`
  — identical to the value listed for `cli/makefun.mjs` in `kit.json`.

## Gate (RULES.txt)

`/output/entry.txt` must be UTF-8 text of 1 to 200 characters, not only
white space. Task limit: one line, 25 words or fewer.

## Runs

1. First run of `python3 main.py`:
   `wrote /output/entry.txt: 87 characters, 17 words`
   (`/output` was writable locally, so no `./entry.txt` fallback was used.)
2. Candidate counts measured with a local Python script (see TRANSCRIPT.md):
   88/17, 83/17, 108/17, 105/19, 86/18 characters/words; final line 87/17.
3. Verified `/output/entry.txt` directly: 87 bytes, 87 characters, 17 words,
   content exactly:
   `I'm at 3% because you needed GPS home, then checked your ex's story at every red light.`
4. Made a small edit to `main.py` (comment above `ENTRY` recording the
   choice rationale; entry text unchanged) and re-ran:
   `wrote /output/entry.txt: 87 characters, 17 words`
   followed by an independent gate assert script printing
   `GATE OK: 87 chars, 17 words`.

## Result

Entry passes the gate exactly: UTF-8, 87 of 200 characters, one line,
17 of 25 words, single sentence, battery-at-3% voice. No GitHub repo was
created and nothing was submitted in this build step.
