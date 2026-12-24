# netops-devops-lab

![NetOps CI](https://github.com/vladimir1915/netops-devops-lab/actions/workflows/ci.yml/badge.svg)

NetOps-to-DevOps CI/CD pipeline za validaciju deklarativnih mrežnih konfiguracija (YAML) pomoću Python-a, pytest-a, Docker-a i GitHub Actions-a.

## Lokalno pokretanje
- py -m pip install -r requirements.txt
- py validator/validate.py configs/network.yml
- py -m pytest -v

## Docker
- docker build -t netops-devops-lab .
- docker run --rm netops-devops-lab
