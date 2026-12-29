#!/usr/bin/env bash
# Talk to server.py over stdio without an SDK: send initialize, initialized and
# one tools/call, then print the start of every line the server writes to stdout.
# Usage: ./raw_stdio.sh [tool] [json-args]      e.g. ./raw_stdio.sh list_vlans '{"site":"hq"}'
TOOL=${1:-delete_vlan}
ARGS=${2:-'{"vlan_id":20,"site":"hq"}'}
{
  echo '{"jsonrpc":"2.0","id":1,"method":"initialize","params":{"protocolVersion":"2025-11-25","capabilities":{},"clientInfo":{"name":"raw_stdio","version":"0"}}}'
  echo '{"jsonrpc":"2.0","method":"notifications/initialized"}'
  echo "{\"jsonrpc\":\"2.0\",\"id\":2,\"method\":\"tools/call\",\"params\":{\"name\":\"$TOOL\",\"arguments\":$ARGS}}"
  sleep 2
} | NETCHANGE_USER=${NETCHANGE_USER:-matt} python server.py 2>/dev/null | cut -c1-${WIDTH:-90}
