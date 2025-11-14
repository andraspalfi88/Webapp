#!/usr/bin/env bash
set -euo pipefail

# deploy.sh - simple helper to provision Docker, clone/update the repo,
# start Docker Compose, run migrations, collectstatic and optionally create
# a superuser. Designed for an Ubuntu-based VM (Oracle Cloud compute).

REPO_DIR=${1:-/opt/workout-app}
REPO_URL=${REPO_URL:-}

echo "Deploy helper starting. Target dir: ${REPO_DIR}"

install_docker() {
  echo "Docker not found. Installing Docker Engine and Compose plugin..."
  sudo apt update
  sudo apt install -y ca-certificates curl gnupg lsb-release
  sudo mkdir -p /etc/apt/keyrings
  curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" \
    | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null
  sudo apt update
  sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
  sudo usermod -aG docker "$USER" || true
  echo "Docker installed. You may need to log out/in for group membership to take effect."
}

if ! command -v docker >/dev/null 2>&1; then
  install_docker
else
  echo "Docker already installed."
fi

if ! docker compose version >/dev/null 2>&1; then
  echo "Warning: 'docker compose' plugin not available. You may need to install the Docker Compose plugin."
fi

# Clone or update repository
if [ -n "${REPO_URL}" ] && [ ! -d "${REPO_DIR}/.git" ]; then
  echo "Cloning repository ${REPO_URL} into ${REPO_DIR}"
  sudo mkdir -p "${REPO_DIR}"
  sudo chown "$USER":"$USER" "${REPO_DIR}"
  git clone "${REPO_URL}" "${REPO_DIR}"
fi

if [ ! -d "${REPO_DIR}" ]; then
  echo "Using current directory as project directory: $(pwd)"
  REPO_DIR=$(pwd)
fi

cd "${REPO_DIR}"

if [ -d .git ]; then
  echo "Pulling latest changes (if any)"
  git pull || true
fi

# Ensure .env exists
if [ ! -f .env ]; then
  if [ -f .env.example ]; then
    cp .env.example .env
    echo ".env created from .env.example — edit it and set DJANGO_SECRET_KEY and DJANGO_DEBUG=False for production"
  else
    echo "No .env or .env.example found — please create a .env file before proceeding"
  fi
fi

echo "Building and starting services with Docker Compose"
docker compose up -d --build

echo "Running migrations"
docker compose run --rm web python manage.py migrate

echo "Collecting static files"
docker compose run --rm web python manage.py collectstatic --noinput

# Optionally create admin user from environment variables
if [ -n "${ADMIN_USERNAME:-}" ] && [ -n "${ADMIN_EMAIL:-}" ] && [ -n "${ADMIN_PASSWORD:-}" ]; then
  echo "Creating superuser '${ADMIN_USERNAME}' (if it does not exist)"
  docker compose run --rm web python manage.py shell -c "from django.contrib.auth import get_user_model; User=get_user_model();\
if not User.objects.filter(username='${ADMIN_USERNAME}').exists(): User.objects.create_superuser('${ADMIN_USERNAME}','${ADMIN_EMAIL}','${ADMIN_PASSWORD}')"
fi

echo "Deployment complete. Your web service should be available on port 8000 of this host."
echo "To view logs: docker compose logs -f web"
