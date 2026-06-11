# Testing Guide

This document describes how to run tests for the document-filler project.

## Setup

Install development dependencies:

```bash
pip install -r requirements-dev.txt
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run with verbose output
```bash
pytest -v
```

### Run only unit tests
```bash
pytest -m unit
```

### Run only integration tests
```bash
pytest -m integration
```

### Run with coverage report
```bash
pytest --cov=src --cov-report=html
```

Coverage report will be generated in `htmlcov/index.html`

### Run a specific test file
```bash
pytest tests/test_fill_docx.py
```

### Run a specific test function
```bash
pytest tests/test_fill_docx.py::TestSanitizeFilename::test_sanitize_removes_spaces
```

## Test Structure

The test suite is organized as follows:

- `tests/conftest.py` - Shared pytest fixtures
- `tests/test_fill_docx.py` - Tests for the fill_docx module
  - `TestSanitizeFilename` - Unit tests for filename sanitization
  - `TestReadCsvRows` - Unit tests for CSV reading
  - `TestFillTemplateForRow` - Integration tests for template filling
  - `TestMain` - Integration tests for the main CLI function

## Test Markers

Tests are marked with markers to allow selective execution:

- `@pytest.mark.unit` - Unit tests (fast, isolated)
- `@pytest.mark.integration` - Integration tests (slower, use real files)

## Continuous Integration

Tests run automatically on:
- Push to `main` or `add-testing-framework` branches
- Pull requests to `main`

The CI workflow tests against Python versions 3.8, 3.9, 3.10, and 3.11.

See `.github/workflows/tests.yml` for details.

## Writing New Tests

When adding new features, follow these guidelines:

1. Add tests to the appropriate file or create a new test file
2. Use descriptive test names that explain what is being tested
3. Mark tests as `@pytest.mark.unit` or `@pytest.mark.integration`
4. Use existing fixtures from `conftest.py` when possible
5. Use `assert` statements for clarity

Example:

```python
@pytest.mark.unit
def test_new_feature_behavior(self):
    """Test that new feature works correctly."""
    result = some_function()
    assert result == expected_value
```

## Debugging Tests

### Run tests with print statements
```bash
pytest -s
```

### Stop on first failure
```bash
pytest -x
```

### Run last failed tests
```bash
pytest --lf
```

### Run with pdb on failure
```bash
pytest --pdb
```

## Coverage Goals

Aim for high test coverage:
- Overall: >80% coverage
- Core functions: >90% coverage
- New code: 100% coverage

Check coverage with:
```bash
pytest --cov=src --cov-report=term-missing
```
