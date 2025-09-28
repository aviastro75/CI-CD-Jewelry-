# Jewelry Inventory Management

CLI inventory + CI/CD example.

## Run
pip install -r requirements.txt
python src/main.py

## Test
python -m pytest -v

## Docker
docker build -t jewelry-inventory .
docker run -it jewelry-inventory

## CI
GitHub Actions workflow in .github/workflows/ci.yml