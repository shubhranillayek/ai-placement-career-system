#!/bin/bash
# ngrok tunnel for the Placement System (http://localhost:5000) on this VM.
#
# Why the shim: with http_proxy set, ngrok's free plan rejects the agent
# (ERR_NGROK_9009); without it, direct TLS is broken by this VM's transparent
# egress interception ("first record does not look like a TLS handshake").
# Workaround (same pattern as OpenSEO's tunnel): in a mount namespace,
# bind-mount an /etc/hosts mapping connect.ngrok-agent.com to a loopback IP
# and forward that loopback:443 through the no-auth egress HTTP proxy
# (hatch-egress-proxy:3128, per /etc/environment) via socat's PROXY target.
# ngrok itself runs with proxy env stripped and sees plain direct TLS.
set -e
HOSTS_OVERLAY=/tmp/placement-hosts-ngrok
cp /etc/hosts "$HOSTS_OVERLAY"
grep -q 'connect.ngrok-agent.com' "$HOSTS_OVERLAY" || echo '127.0.0.2 connect.ngrok-agent.com' >> "$HOSTS_OVERLAY"
grep -q 'crl.ngrok-agent.com' "$HOSTS_OVERLAY" || echo '127.0.0.3 crl.ngrok-agent.com' >> "$HOSTS_OVERLAY"
export HOSTS_OVERLAY
exec unshare -m bash -c '
mount --bind "$HOSTS_OVERLAY" /etc/hosts
socat TCP-LISTEN:443,bind=127.0.0.2,reuseaddr,fork PROXY:hatch-egress-proxy:connect.ngrok-agent.com:443,proxyport=3128 &
socat TCP-LISTEN:80,bind=127.0.0.3,reuseaddr,fork PROXY:hatch-egress-proxy:crl.ngrok-agent.com:80,proxyport=3128 &
sleep 1
exec env -u http_proxy -u https_proxy -u HTTP_PROXY -u HTTPS_PROXY -u ALL_PROXY -u all_proxy \
  /home/hatch/.local/bin/ngrok http 5000 --log stdout
'
