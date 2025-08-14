terraform {
  required_providers {
    docker = {
      source  = "kreuzwerker/docker"
      version = "~> 3.0"
    }
  }
}

provider "docker" {}

resource "docker_network" "django_network" {
  name = "django_network"
}

resource "docker_container" "db" {
  name    = "db"
  image   = "postgres:14-alpine"
  restart = "always"

  env = [
    "POSTGRES_PASSWORD=postgres",
    "POSTGRES_USER=postgres",
    "POSTGRES_DB=postgres"
  ]

  networks_advanced {
    name = docker_network.django_network.name
  }

  ports {
    internal = 5432
    external = 5432
  }

  volumes {
    host_path      = abspath("${path.module}/postgres_data")
    container_path = "/var/lib/postgresql/data"
  }
}

resource "docker_image" "django_image" {
  name = "trainee_django:latest"

  build {
    context    = "${path.module}/backend"
    dockerfile = "Dockerfile"
  }
}

resource "docker_container" "web" {
  name    = "trainee_django"
  image   = docker_image.django_image.name
  restart = "always"

  networks_advanced {
    name = docker_network.django_network.name
  }

  env = [
    "DATABASE_NAME=postgres",
    "DATABASE_USER=postgres",
    "DATABASE_PASSWORD=postgres",
    "DATABASE_HOST=db",
    "DATABASE_PORT=5432"
  ]

  ports {
    internal = 8000
    external = 8000
  }

  volumes {
    host_path      = abspath("${path.module}/backend")
    container_path = "/app"
  }

  volumes {
    host_path      = abspath("${path.module}/media")
    container_path = "/app/media"
  }

  depends_on = [docker_container.db]
}
