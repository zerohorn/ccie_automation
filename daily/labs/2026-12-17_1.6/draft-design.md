# Draft design v0.3: "one assistant for operations"

For Task 5. A colleague wrote this for the Northgate scenario and wants your sign-off. Some of these decisions are sound.

- **D1** The assistant sits between Splunk and the pager, so on-call only sees summarised alerts.
- **D2** One agent handles R1, R2 and R4. It uses one service account with Catalyst Center admin rights and privilege 15 on every switch, so it can investigate and fix without hand-offs.
- **D3** It reaches Catalyst Center through Cisco's open-source Catalyst Center MCP server. The system prompt says "do not make any changes", so this path is read-only.
- **D4** The agent may call any tool marked `readOnlyHint: true` without asking. We read the marker from each server's tool list. Two of the servers are community projects.
- **D5** For a fix, the agent posts its plan in chat. When someone answers "yes", it sets `user_confirmed=true` and pushes the VLAN over SSH.
- **D6** If the check after a fix fails, the agent plans again and retries until the check passes.
- **D7** For R5, the agent reads every config each night and writes pass or fail. Temperature is 0, so auditors will get the same result every time.
- **D8** The model is a vendor-hosted API. Configs and logs go over TLS.
- **D9** Every tool call goes to its own Splunk index, kept 400 days: caller, tool, arguments, result code.
- **D10** Prompts, tool lists and limits live in GitLab. Changing them needs a review by a network engineer.
