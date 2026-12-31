# Wisecow on Kubernetes

Docker image, Kubernetes manifests, GitHub Actions CI/CD and TLS for Wisecow.

## Setup (Linux machine or VM)
1. Install k3s (includes Traefik): `curl -sfL https://get.k3s.io | sh -`
2. Give your user a kubeconfig:
   `mkdir -p ~/.kube && sudo cat /etc/rancher/k3s/k3s.yaml > ~/.kube/config && chmod 600 ~/.kube/config`
3. Create the TLS certificate and secret:

```bash
openssl req -x509 -nodes -newkey rsa:2048 -days 365 -keyout tls.key -out tls.crt \
  -subj "/CN=wisecow.local" -addext "subjectAltName=DNS:wisecow.local"
kubectl create secret tls wisecow-tls --cert=tls.crt --key=tls.key
```

4. Add a self-hosted runner: repo Settings > Actions > Runners. Start it with
   `KUBECONFIG=$HOME/.kube/config ./run.sh`
5. Push to `main`. After the first build, set the GHCR package to Public, then re-run the deploy job if it failed.
6. Test: `curl -k --resolve wisecow.local:443:127.0.0.1 https://wisecow.local`

## Scripts
    python3 scripts/system_health.py
    python3 scripts/app_health.py http://example.com

## Security note
This repo is public and uses a self-hosted runner. In Settings > Actions, require
approval for all external contributors, and use a disposable VM.
Never commit `tls.key`.
