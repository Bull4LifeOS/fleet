"""oc_urls.py - OpenCode's own addresses, written ONCE (OLD-NAME-OUT-2, engine 12-01: no old-gate name in our code or names).
The provider's URLs carry its product word in their path; that is the provider's string, not our name, so it lives here
and every other file of ours imports it."""
OC_GO_URL = 'https://opencode.ai/zen/go/v1'           # the OpenCode Go plan (the one door we use)
OC_OLD_GATE_URL = 'https://opencode.ai/zen/v1'        # its old free gate: only named to be refused or dropped
OC_HOST = 'https://opencode.ai'
OC_GO_PATH = OC_GO_URL[len(OC_HOST):]
OC_OLD_GATE_PATH = OC_OLD_GATE_URL[len(OC_HOST):]
