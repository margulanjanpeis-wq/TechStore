FROM python:3.11-slim
WORKDIR /tests
RUN pip install --no-cache-dir pytest==7.4.3
COPY test_auth_unit.py conftest.py ./
CMD ["python", "-m", "pytest", "-v", "test_auth_unit.py"]
