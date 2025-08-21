# JSONPlaceholder API Testing Framework

![Python](https://img.shields.io/badge/python-3.11+-blue.svg)
![Playwright](https://img.shields.io/badge/playwright-1.45+-green.svg)
![Pytest](https://img.shields.io/badge/pytest-8.0+-red.svg)
![Pydantic](https://img.shields.io/badge/pydantic-2.8+-purple.svg)
![Docker](https://img.shields.io/badge/docker-ready-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

A comprehensive Python-based API testing framework for [JSONPlaceholder](https://jsonplaceholder.typicode.com) using Playwright's APIRequestContext and Pydantic for data validation. Built with enterprise-grade quality standards, parallel execution, HTML reporting, and Docker containerization.

## 🚀 Quick Start

### Prerequisites

* **Python 3.11+**
* **Make** (for easy command execution)
* **Docker** (optional, for containerized testing)

### 5-Minute Setup

```bash
# 1) Clone the repository
git clone <repository-url>
cd jsonplaceholder-api-testing

# 2) Setup everything with one command
make setup

# 3) Run all tests
make test
```

That's it! 🎉 The framework is ready to use.

## 📋 What's Included

### 🧪 **Comprehensive API Testing**
- **REST API Testing**: Full HTTP request/response validation with Playwright
- **Pydantic Validation**: Automatic response structure validation
- **Parallel Execution**: Fast test execution with pytest-xdist
- **HTML Reports**: Beautiful test reports with pytest-html
- **Multiple Test Types**: Smoke, regression, performance, and security tests

### 🛠️ **Development Tools**
- **Makefile Commands**: 20+ commands for streamlined development
- **Docker Support**: Containerized testing environment
- **Mock Server**: Local JSONPlaceholder server for offline testing
- **Environment Configuration**: Flexible configuration management

### 🏗️ **Enterprise Architecture**
- **Clean Code Structure**: Organized with SOLID principles
- **Type Safety**: Full Pydantic type validation
- **Logging**: Structured logging with configurable levels
- **CI/CD Ready**: GitHub Actions workflow included

## 🎯 Available Make Commands

Run `make help` to see all available commands with descriptions.

### 🔧 **Setup & Installation**

```bash
make help          # Show all available commands
make setup         # Complete development environment setup
make install       # Install project dependencies only
make dev-install   # Install development dependencies
```

### 🧪 **Testing Commands**

```bash
# Basic Testing
make test          # Run all tests with parallel execution
make test-api      # Run API tests only
make quick         # Run smoke tests only (fastest)

# Test Categories
make test-smoke       # Quick validation tests
make test-regression  # Full validation tests
make test-performance # Performance benchmarks
make test-security    # Security validation

# Advanced Testing
make test-serial   # Run tests without parallel execution
make test-verbose  # Run with maximum verbosity
make full         # Run complete test suite (all categories)
```

### 🐳 **Docker Commands**

```bash
# Docker Testing
make docker-build     # Build Docker image
make docker-test      # Run tests in Docker container
make docker-clean     # Clean up Docker resources

# Docker Compose
make docker-compose-up   # Run with docker-compose
make docker-compose-down # Stop docker-compose services
```

### 🔄 **Mock Server**

```bash
# Local Testing
make mock-server      # Start local JSONPlaceholder mock server
make test-mock        # Run tests against local mock server
make mock-server-stop # Stop mock server
```

### 📊 **Reports & Utilities**

```bash
# Reports
make reports      # Open test reports in browser
make clean        # Clean up generated files
make deep-clean   # Deep clean including Docker resources

# Information
make info         # Show project information
make status       # Show current status (reports, containers, env)
```

### 🚀 **Development Workflows**

```bash
# Development
make dev          # Full development workflow (setup + test)
make ci           # Run CI-like tests locally

# Quick Workflows
make quick        # Quick smoke tests
make full         # Complete test suite
```

## 📁 Project Structure

```
jsonplaceholder-api-testing/
├── src/                     # Source code
│   ├── api/                # API clients for each resource
│   ├── config/             # Configuration management
│   ├── core/               # Base classes and framework components
│   ├── models/             # Pydantic data models
│   └── utils/              # Utilities and helpers
├── tests/                   # Test suites
│   ├── api/                # API test cases
│   └── conftest.py         # Pytest configuration and fixtures
├── testdata/               # Test data and fixtures
│   └── db.json            # Mock server data
├── reports/                # HTML test reports (generated)
├── docs/                   # Documentation
├── .github/workflows/      # CI/CD pipelines
├── Dockerfile             # Docker container definition
├── docker-compose.yml     # Multi-service Docker setup
├── Makefile              # Development workflow commands
├── requirements.txt       # Python dependencies
├── pyproject.toml        # Project configuration
└── pytest.ini           # Pytest settings
```

## 🔧 Configuration

### Environment Variables

The framework supports flexible configuration via environment variables:

| Variable | Default | Description |
|----------|---------|-------------|
| `JSONPLACEHOLDER_BASE_URL` | `https://jsonplaceholder.typicode.com` | API base URL |
| `JSONPLACEHOLDER_TIMEOUT` | `30000` | Request timeout (ms) |
| `JSONPLACEHOLDER_LOG_LEVEL` | `INFO` | Logging level |
| `TEST_TIMEOUT` | `30` | Test timeout (seconds) |
| `TEST_PARALLEL_WORKERS` | `4` | Number of parallel workers |

### Configuration Examples

```bash
# Test against local mock server
JSONPLACEHOLDER_BASE_URL=http://localhost:3000 make test

# Increase timeout for slow environments
JSONPLACEHOLDER_TIMEOUT=60000 make test

# Debug mode with verbose logging
JSONPLACEHOLDER_LOG_LEVEL=DEBUG make test-verbose

# Custom parallel workers
TEST_PARALLEL_WORKERS=8 make test
```

## 📚 API Resources Covered

The framework provides comprehensive testing for all JSONPlaceholder endpoints:

### 🗂️ **Resource Types**
- **Posts** (`/posts`) - Blog posts with title, body, userId
- **Comments** (`/comments`) - Post comments with email validation
- **Users** (`/users`) - User profiles with address and company info
- **Albums** (`/albums`) - Photo albums belonging to users
- **Photos** (`/photos`) - Images with URLs and thumbnails
- **Todos** (`/todos`) - Task items with completion status

### 🔍 **Test Coverage**
- ✅ **GET Operations**: Retrieve single items and collections
- ✅ **POST Operations**: Create new resources
- ✅ **PUT Operations**: Update entire resources
- ✅ **PATCH Operations**: Partial resource updates
- ✅ **DELETE Operations**: Remove resources
- ✅ **Query Parameters**: Filtering and pagination
- ✅ **Error Handling**: Invalid IDs, malformed requests
- ✅ **Schema Validation**: Response structure verification

## 🧪 Test Categories

### 🚀 **Smoke Tests** (`make test-smoke`)
Quick validation tests that verify basic API functionality:
- API endpoint availability
- Basic CRUD operations
- Response format validation
- **Runtime**: ~30 seconds

### 🔍 **Regression Tests** (`make test-regression`)
Comprehensive validation of all functionality:
- All endpoints and methods
- Edge cases and error conditions
- Data integrity validation
- **Runtime**: ~5 minutes

### ⚡ **Performance Tests** (`make test-performance`)
Response time and throughput validation:
- Response time benchmarks
- Concurrent request handling
- Load testing scenarios
- **Runtime**: ~2 minutes

### 🔒 **Security Tests** (`make test-security`)
Security-focused validation:
- Input validation testing
- Error message analysis
- Authentication scenarios
- **Runtime**: ~1 minute

## 🐳 Docker Usage

### Local Docker Testing

```bash
# Build and run tests in container
make docker-test

# Or step by step
make docker-build
make docker-run
```

### Docker Compose with Mock Server

```bash
# Start tests with local mock server
make docker-compose-up

# Stop all services
make docker-compose-down
```

### Custom Docker Commands

```bash
# Run specific test category in Docker
docker run --rm -v $(pwd)/reports:/app/reports \
  -e JSONPLACEHOLDER_BASE_URL=https://jsonplaceholder.typicode.com \
  jsonplaceholder-api-tests pytest -m smoke

# Run with custom environment
docker run --rm -v $(pwd)/reports:/app/reports \
  -e JSONPLACEHOLDER_LOG_LEVEL=DEBUG \
  jsonplaceholder-api-tests
```

## 📊 Test Reports

### HTML Reports

All test runs generate beautiful HTML reports with:
- ✅ Test results summary with pass/fail counts
- 📊 Execution time statistics
- 🔍 Detailed test case information
- 🐛 Failure details with stack traces
- 📈 Historical trends (when run multiple times)

### Accessing Reports

```bash
# View latest report
make reports

# Manual access
open reports/pytest_report.html
```

### Report Types

Different test commands generate specific reports:
- `make test` → `reports/pytest_report.html`
- `make test-smoke` → `reports/smoke_report.html`
- `make test-api` → `reports/api_report.html`
- `make test-mock` → `reports/mock_report.html`

## 🚀 CI/CD Integration

### GitHub Actions

The framework includes a complete GitHub Actions workflow:

```yaml
# Triggered on:
- Push to main/develop
- Pull requests to main/develop

# Features:
- Multi-Python version testing (3.11, 3.12)
- Parallel execution with pytest-xdist
- HTML report generation
- Docker testing
- Artifact upload with 30-day retention
```

### Local CI Simulation

```bash
# Run the same tests as CI
make ci
```

### Custom CI Configuration

The workflow can be customized via environment variables:

```yaml
env:
  JSONPLACEHOLDER_BASE_URL: https://jsonplaceholder.typicode.com
  JSONPLACEHOLDER_TIMEOUT: 30000
  JSONPLACEHOLDER_LOG_LEVEL: INFO
```

## 🛠️ Development Guide

### Adding New Tests

1. **Create test file** in `tests/api/`
2. **Use existing fixtures** from `conftest.py`
3. **Follow naming convention**: `test_<resource>_<operation>.py`
4. **Add appropriate markers**: `@pytest.mark.smoke`, `@pytest.mark.regression`

Example:
```python
import pytest
from src.models.post import Post

@pytest.mark.smoke
def test_get_post_by_id(api_client):
    """Test retrieving a post by ID."""
    response = api_client.get("/posts/1")
    assert response.ok
    assert response.status_code == 200
    
    post = response.validate_model(Post)
    assert post.id == 1
    assert post.title
    assert post.body
    assert post.userId > 0
```

### Adding New API Clients

1. **Create client** in `src/api/`
2. **Inherit from BaseAPIClient**
3. **Add resource-specific methods**
4. **Include proper error handling**

### Extending Configuration

1. **Add settings** to `src/config/settings.py`
2. **Use Pydantic BaseSettings**
3. **Add environment variable support**
4. **Update documentation**

## 🔧 Troubleshooting

### Common Issues

#### **Installation Problems**
```bash
# Python version issues
python --version  # Should be 3.11+

# Missing dependencies
make clean && make setup

# Playwright browser issues
playwright install
```

#### **Test Execution Issues**
```bash
# Permission errors
chmod +x scripts/*

# Port conflicts (mock server)
make mock-server-stop
lsof -ti:3000 | xargs kill -9

# Docker issues
make docker-clean
docker system prune -f
```

#### **Performance Issues**
```bash
# Reduce parallel workers
TEST_PARALLEL_WORKERS=2 make test

# Run tests serially
make test-serial

# Increase timeouts
JSONPLACEHOLDER_TIMEOUT=60000 make test
```

### Debug Mode

```bash
# Enable debug logging
JSONPLACEHOLDER_LOG_LEVEL=DEBUG make test-verbose

# Single test with debugging
pytest tests/api/test_posts.py::test_get_post_by_id -vvv --tb=long
```

### Getting Help

```bash
# Show project information
make info

# Show current status
make status

# Show all available commands
make help
```

## 🤝 Contributing

1. **Fork the repository**
2. **Create feature branch**: `git checkout -b feature/amazing-feature`
3. **Make changes** following the project structure
4. **Run quality checks**: `make ci`
5. **Commit changes**: `git commit -m 'Add amazing feature'`
6. **Push to branch**: `git push origin feature/amazing-feature`
7. **Open Pull Request**

### Development Standards

- ✅ **Type Hints**: Use Python type annotations
- ✅ **Pydantic Models**: Validate all API responses
- ✅ **Test Coverage**: Write tests for new functionality
- ✅ **Documentation**: Update README and docstrings
- ✅ **Clean Code**: Follow SOLID principles

## 📝 Examples

### Basic Usage Examples

```bash
# Quick validation
make quick

# Full test suite
make full

# Test specific endpoint
pytest tests/api/test_posts.py -v

# Test with custom environment
JSONPLACEHOLDER_BASE_URL=http://localhost:3000 make test

# Generate specific report
pytest tests/api/ --html=reports/custom_report.html --self-contained-html
```

### Advanced Usage Examples

```bash
# Performance testing with custom workers
TEST_PARALLEL_WORKERS=8 make test-performance

# Security testing with debug logs
JSONPLACEHOLDER_LOG_LEVEL=DEBUG make test-security

# Mock server testing workflow
make mock-server &
sleep 3
JSONPLACEHOLDER_BASE_URL=http://localhost:3000 make test
make mock-server-stop

# Docker testing with volume mounts
docker run --rm \
  -v $(pwd)/reports:/app/reports \
  -v $(pwd)/testdata:/app/testdata \
  -e JSONPLACEHOLDER_BASE_URL=http://host.docker.internal:3000 \
  jsonplaceholder-api-tests
```

## 📊 Performance Benchmarks

### Typical Execution Times

| Test Category | Local | Docker | CI/CD |
|---------------|-------|--------|-------|
| Smoke Tests | 30s | 45s | 1m |
| Regression Tests | 5m | 7m | 8m |
| Performance Tests | 2m | 3m | 4m |
| Full Suite | 8m | 12m | 15m |

### Optimization Tips

- **Use parallel execution**: `make test` (default with `-n auto`)
- **Run category-specific tests**: `make test-smoke` for quick feedback
- **Use local mock server**: `make test-mock` for offline testing
- **Optimize Docker builds**: Use multi-stage builds and layer caching

## 🔗 Resources

### Documentation
- **JSONPlaceholder API**: https://jsonplaceholder.typicode.com
- **Playwright Python**: https://playwright.dev/python/
- **Pytest**: https://docs.pytest.org/
- **Pydantic**: https://pydantic.dev/

### Related Projects
- **PokéAPI Testing Framework**: Similar enterprise-grade API testing framework
- **Playwright Examples**: Official Playwright examples and patterns

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🙏 Acknowledgments

- **JSONPlaceholder** - Fake Online REST API for Testing and Prototyping
- **Playwright** - Fast and reliable end-to-end testing framework
- **Pytest** - The pytest framework makes it easy to write small tests
- **Pydantic** - Data validation and settings management using Python type annotations

---

**Built with ❤️ using Playwright, Python, Pydantic, and enterprise-grade development practices**

## 🆘 Support

If you encounter any issues or have questions:

1. **Check the troubleshooting section** above
2. **Run `make info`** to check your environment
3. **Run `make help`** to see all available commands
4. **Check existing issues** in the repository
5. **Create a new issue** with detailed information

**Happy Testing! 🚀**
