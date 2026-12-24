# netops-devops-lab

![NetOps CI](https://github.com/vladimir1915/netops-devops-lab/actions/workflows/ci.yml/badge.svg)

NetOps-to-DevOps CI/CD pipeline for validating declarative network configurations (YAML) using Python, pytest, Docker, and GitHub.
## Local Setup
- py -m pip install -r requirements.txt
- py validator/validate.py configs/network.yml
- py -m pytest -v

## Docker
- docker build -t netops-devops-lab .
- docker run --rm netops-devops-lab
