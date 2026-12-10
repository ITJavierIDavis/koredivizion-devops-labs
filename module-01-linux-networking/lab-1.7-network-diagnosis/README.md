# Lab 1.7: Network diagnosis

**Runs on: Codespaces** · Lesson 1.7, Networking foundations · Mini assignment 1-C

Practice task: resolve a hostname, inspect the route used to reach it, check listening ports, test TCP reachability and retrieve HTTP response headers, recording **which layer** each command proves. Then use and extend `network_diagnostics.sh`, a script that reports DNS, TCP and HTTP separately with meaningful exit codes.

**Time:** about 50 minutes. **You'll commit:** `evidence.md`, `layers.txt` and your extended `network_diagnostics.sh`.

```bash
cd module-01-linux-networking/lab-1.7-network-diagnosis
```

## Step 1: Your own interface and route

```bash
ip -brief addr
ip route
ip route get 1.1.1.1
```

✅ **Check:** you can point to your IP address and prefix (for example `/16` or `/24`), your default gateway (`default via ...`) and the interface used to reach `1.1.1.1`.

## Step 2: DNS

```bash
getent hosts example.com
dig +short example.com
dig +short AAAA example.com
dig example.com | grep -E 'status:|SERVER:'
dig nosuch.example.com | grep 'status:'
cat /etc/resolv.conf
```

✅ **Check:** `example.com` resolves (`status: NOERROR`), `nosuch.example.com` doesn't (`status: NXDOMAIN`), and you know which DNS server answered (`SERVER:`).

## Step 3: Listening ports

Start a small local web server in the background, then look at the listeners:

```bash
mkdir -p /tmp/site && echo "lab 1.7" > /tmp/site/index.html
python3 -m http.server 8000 --directory /tmp/site > /dev/null 2>&1 &
sleep 1
ss -lnt
ss -lnt | grep ':8000'
```

✅ **Check:** something is listening on port 8000. `0.0.0.0` means every address; `127.0.0.1` would mean this machine only.

## Step 4: TCP reachability and HTTP

```bash
nc -zv -w 3 example.com 443
nc -zv -w 3 127.0.0.1 8000
nc -zv -w 3 127.0.0.1 8001
curl -I https://example.com
curl -I http://127.0.0.1:8000/
curl -I http://127.0.0.1:8000/missing
```

✅ **Check:** 443 and 8000 succeed, 8001 is **refused** (nothing listening), and you saw both a `200` and a `404` status line.

## ⏸ Pause and try it

Run `ping -c 3 example.com`. Did it work? Codespaces and many cloud networks block ICMP, the protocol ping uses. What did `nc` and `curl` prove that ping can't?

## Step 5: Record the layers

Write one line per check into `layers.txt` in this format:

```text
LAYER    COMMAND                 RESULT
DNS      getent hosts example.com  resolved to <ip>
ROUTE    ip route get 1.1.1.1      via <gateway> dev <interface>
TCP      nc -zv example.com 443    succeeded
HTTP     curl -I https://...       200
```

## Step 6: The diagnostics script

Read the starter script, then run it against each case and record the exit code each time:

```bash
cat network_diagnostics.sh
./network_diagnostics.sh;                               echo "exit $?"
./network_diagnostics.sh nosuch.example.com;            echo "exit $?"
./network_diagnostics.sh 127.0.0.1 8001;                echo "exit $?"
SCHEME=http URL_PATH=/missing ./network_diagnostics.sh 127.0.0.1 8000; echo "exit $?"
SCHEME=http ./network_diagnostics.sh 127.0.0.1 8000;    echo "exit $?"
```

✅ **Check:** you saw exit codes 0, 1, 2, 3 and 0. Each code points to a different layer, so a monitoring tool or a teammate knows where to look without reading the output.

**Extend it** (required for 1-C). Pick one:

- Accept several hosts in a `TARGETS` variable and check each one, exiting with the worst result.
- Add a timing line that shows how long the HTTP request took (`curl -w '%{time_total}'`).
- Add a `--quiet` option that prints nothing and only sets the exit code.

Keep the existing exit codes, keep it free of credentials, and run `shellcheck network_diagnostics.sh` until it's clean.

## ⏸ Pause and try it

For each exit code 1, 2 and 3, write the first thing you'd check if a teammate reported it.

## Clean up

```bash
kill %1 2>/dev/null || pkill -f "http.server 8000"
rm -r /tmp/site
```

## Evidence

```bash
cp evidence-template.md evidence.md   # then fill it in
git add evidence.md layers.txt network_diagnostics.sh
git commit -m "Module 01: lab 1.7 network diagnosis"
git push
```

## Done when

- [ ] `layers.txt` maps each command to the layer it proves.
- [ ] You saw every exit code from the script and know what each means.
- [ ] Your extension works, keeps the exit codes, and passes `shellcheck`.
