# Offline policy-decision enforcement fixture

A few dozen lines that show an agent action running, or not, after a stub policy decision point permits, denies, times out, or cannot be reached.

```bash
cd contributions/T001-AISVS/pdp_enforcement
python3 -m unittest test_enforcement.py -v
```

No network, no product, and no installed package. The tests are a local record of which actions executed. They are not a security assessment of any system.

The comparison with AISVS 9.5.8 and AI Exchange pull request 287 is in `BRIEFING.md`.
