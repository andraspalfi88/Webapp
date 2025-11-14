# Deploying to Oracle Cloud (Compute VM) — Minimal Guide

This guide shows a straightforward path to deploy the app to an Oracle Cloud Always Free Compute instance using Docker and Docker Compose.

Prerequisites
- A domain name pointing to your Oracle VM public IP (recommended for TLS).
- An Oracle Cloud Compute instance (Ubuntu) with public IP.
- Docker and Docker Compose installed on the instance.

High-level steps
1. Create a Compute instance in Oracle Cloud (Ubuntu 22.04/24.04 recommended).
2. SSH into the instance and install Docker & Docker Compose.
3. Clone this repository on the VM.
4. Create a `.env` file from `.env.example` and set a secure `DJANGO_SECRET_KEY` and `DJANGO_DEBUG=False`.
5. Start services with `docker-compose up -d`.
6. Run migrations and create an admin user.

Commands (on the Oracle VM)

Install Docker & Docker Compose (Ubuntu example):
```bash
sudo apt update
sudo apt install -y ca-certificates curl gnupg lsb-release
sudo mkdir -p /etc/apt/keyrings
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu \
  $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
sudo usermod -aG docker $USER
newgrp docker
```

Clone repo and prepare env:
```bash
git clone <your-repo-url> app
cd app
cp .env.example .env
# Edit .env: set DJANGO_SECRET_KEY, DJANGO_DEBUG=False, DJANGO_ALLOWED_HOSTS=your.domain
# Optionally set DATABASE_URL to use an external managed Postgres; compose uses the internal Postgres by default
```

Start services and run migrations:
```bash
docker compose up -d --build
docker compose run --rm web python manage.py migrate
docker compose run --rm web python manage.py createsuperuser
docker compose run --rm web python manage.py collectstatic --noinput
```

Access the site
- Visit `http://<YOUR_VM_IP>:8000/` or, if you have a domain and proxy/TLS set up, `https://your.domain`.
- Admin: `http://<VM_IP>:8000/admin/`

Notes & recommendations
- Use a managed Postgres for production (set `DATABASE_URL` in `.env`) instead of the bundled Postgres container.
- For TLS and production readiness, add an Nginx or Caddy reverse proxy to terminate TLS and forward to the `web` container.
- Consider adding a `systemd` unit that runs `docker compose` on boot, or enable Docker Compose's restart policies (already included for `db`).
- For automatic builds and CI, add a GitHub Actions workflow that builds and pushes a Docker image to a registry and then SSHs to the VM to pull and restart.

If you want, I can:
- Add an optional `caddy` service to `docker-compose.yml` to get automatic HTTPS via Let's Encrypt.
- Add a GitHub Actions workflow for CI/CD that builds and pushes the image.
- Prepare a single-script `deploy.sh` that automates clone, .env creation, and bringing up compose on the VM.
