# JSONPlaceholder API Testing Framework Makefile
# ==============================================

.PHONY: help install setup test test-api test-smoke test-performance test-security
.PHONY: docker-build docker-run docker-test docker-clean
.PHONY: reports clean dev-install
.PHONY: mock-server mock-server-stop
.DEFAULT_GOAL := help

# Colors for output
RED := \033[0;31m
GREEN := \033[0;32m
YELLOW := \033[0;33m
BLUE := \033[0;34m
PURPLE := \033[0;35m
CYAN := \033[0;36m
WHITE := \033[0;37m
NC := \033[0m # No Color

# Variables
VENV_DIR := .venv
VENV_BIN := $(VENV_DIR)/bin
PYTHON := $(VENV_BIN)/python
PIP := $(VENV_BIN)/pip
PYTEST := $(VENV_BIN)/pytest
PLAYWRIGHT := $(VENV_BIN)/playwright
DOCKER_IMAGE := jsonplaceholder-api-tests
CONTAINER_NAME := jsonplaceholder-api-tests
MOCK_CONTAINER := jsonplaceholder-mock
REPORTS_DIR := reports

help: ## Show this help message
	@echo "$(CYAN)JSONPlaceholder API Testing Framework$(NC)"
	@echo "$(CYAN)=====================================$(NC)"
	@echo ""
	@echo "$(YELLOW)Available commands:$(NC)"
	@awk 'BEGIN {FS = ":.*?## "} /^[a-zA-Z_-]+:.*?## / {printf "  $(GREEN)%-20s$(NC) %s\n", $$1, $$2}' $(MAKEFILE_LIST)

# Installation and Setup
# =====================

install: ## Install project dependencies
	@echo "$(BLUE)Installing dependencies...$(NC)"
	$(PIP) install --upgrade pip
	$(PIP) install -r requirements.txt

setup: install ## Setup development environment
	@echo "$(BLUE)Setting up development environment...$(NC)"
	playwright install
	mkdir -p $(REPORTS_DIR)
	@echo "$(GREEN)✓ Setup complete!$(NC)"

dev-install: ## Install development dependencies
	@echo "$(BLUE)Installing development dependencies...$(NC)"
	$(PIP) install -e ".[dev]"

# Testing
# =======

test: ## Run all tests with parallel execution
	@echo "$(BLUE)Running all tests...$(NC)"
	pytest -n auto --html=$(REPORTS_DIR)/pytest_report.html --self-contained-html -v

test-api: ## Run API tests only
	@echo "$(BLUE)Running API tests...$(NC)"
	pytest tests/api/ -n auto --html=$(REPORTS_DIR)/api_report.html --self-contained-html -v

test-smoke: ## Run smoke tests only
	@echo "$(BLUE)Running smoke tests...$(NC)"
	pytest -m smoke -n auto --html=$(REPORTS_DIR)/smoke_report.html --self-contained-html -v

test-regression: ## Run regression tests only
	@echo "$(BLUE)Running regression tests...$(NC)"
	pytest -m regression -n auto --html=$(REPORTS_DIR)/regression_report.html --self-contained-html -v

test-performance: ## Run performance tests only
	@echo "$(BLUE)Running performance tests...$(NC)"
	pytest -m performance --html=$(REPORTS_DIR)/performance_report.html --self-contained-html -v

test-security: ## Run security tests only
	@echo "$(BLUE)Running security tests...$(NC)"
	pytest -m security --html=$(REPORTS_DIR)/security_report.html --self-contained-html -v

test-serial: ## Run tests serially (no parallel execution)
	@echo "$(BLUE)Running tests serially...$(NC)"
	pytest --html=$(REPORTS_DIR)/serial_report.html --self-contained-html -v

test-verbose: ## Run tests with maximum verbosity
	@echo "$(BLUE)Running tests with verbose output...$(NC)"
	pytest -n auto -vvv --tb=long --html=$(REPORTS_DIR)/verbose_report.html --self-contained-html

# Docker Commands
# ==============

docker-build: ## Build Docker image for testing
	@echo "$(BLUE)Building Docker image...$(NC)"
	docker build -t $(DOCKER_IMAGE) .
	@echo "$(GREEN)✓ Docker image built successfully!$(NC)"

docker-run: docker-build ## Run tests in Docker container
	@echo "$(BLUE)Running tests in Docker container...$(NC)"
	docker run --rm \
		-v $(PWD)/$(REPORTS_DIR):/app/$(REPORTS_DIR) \
		-e JSONPLACEHOLDER_BASE_URL=https://jsonplaceholder.typicode.com \
		-e JSONPLACEHOLDER_TIMEOUT=30000 \
		-e JSONPLACEHOLDER_LOG_LEVEL=INFO \
		--name $(CONTAINER_NAME) \
		$(DOCKER_IMAGE)
	@echo "$(GREEN)✓ Docker tests completed!$(NC)"

docker-test: docker-run ## Alias for docker-run

docker-compose-up: ## Run tests using docker-compose
	@echo "$(BLUE)Starting tests with docker-compose...$(NC)"
	docker-compose up --build api-tests
	@echo "$(GREEN)✓ Docker compose tests completed!$(NC)"

docker-compose-down: ## Stop docker-compose services
	@echo "$(BLUE)Stopping docker-compose services...$(NC)"
	docker-compose down
	@echo "$(GREEN)✓ Services stopped!$(NC)"

docker-clean: ## Clean up Docker images and containers
	@echo "$(BLUE)Cleaning up Docker resources...$(NC)"
	-docker stop $(CONTAINER_NAME) $(MOCK_CONTAINER) 2>/dev/null || true
	-docker rm $(CONTAINER_NAME) $(MOCK_CONTAINER) 2>/dev/null || true
	-docker rmi $(DOCKER_IMAGE) 2>/dev/null || true
	docker system prune -f
	@echo "$(GREEN)✓ Docker cleanup completed!$(NC)"

# Mock Server
# ===========

mock-server: ## Start local mock server
	@echo "$(BLUE)Starting mock server...$(NC)"
	docker-compose up -d mock-server
	@echo "$(GREEN)✓ Mock server started at http://localhost:3000$(NC)"
	@echo "$(YELLOW)To run tests against mock server, use:$(NC)"
	@echo "  JSONPLACEHOLDER_BASE_URL=http://localhost:3000 make test"

mock-server-stop: ## Stop local mock server
	@echo "$(BLUE)Stopping mock server...$(NC)"
	docker-compose stop mock-server
	docker-compose rm -f mock-server
	@echo "$(GREEN)✓ Mock server stopped!$(NC)"

test-mock: mock-server ## Run tests against local mock server
	@echo "$(BLUE)Running tests against mock server...$(NC)"
	@sleep 3  # Wait for server to start
	JSONPLACEHOLDER_BASE_URL=http://localhost:3000 pytest -n auto --html=$(REPORTS_DIR)/mock_report.html --self-contained-html -v
	@$(MAKE) mock-server-stop

# Reports and Utilities
# ====================

reports: ## Open test reports in browser
	@echo "$(BLUE)Opening test reports...$(NC)"
	@if [ -f "$(REPORTS_DIR)/pytest_report.html" ]; then \
		open $(REPORTS_DIR)/pytest_report.html || xdg-open $(REPORTS_DIR)/pytest_report.html || echo "$(YELLOW)Please open $(REPORTS_DIR)/pytest_report.html manually$(NC)"; \
	else \
		echo "$(RED)No test reports found. Run 'make test' first.$(NC)"; \
	fi

clean: ## Clean up generated files and directories
	@echo "$(BLUE)Cleaning up...$(NC)"
	rm -rf $(REPORTS_DIR)/*
	rm -rf .pytest_cache/
	rm -rf __pycache__/
	find . -type d -name "__pycache__" -exec rm -rf {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete 2>/dev/null || true
	find . -type f -name "*.pyo" -delete 2>/dev/null || true
	find . -type f -name "*.log" -delete 2>/dev/null || true
	@echo "$(GREEN)✓ Cleanup completed!$(NC)"

deep-clean: clean docker-clean ## Deep clean including Docker resources
	@echo "$(GREEN)✓ Deep cleanup completed!$(NC)"

# Development Workflows
# ====================

dev: setup ## Setup development environment and run tests
	@echo "$(BLUE)Running development workflow...$(NC)"
	@$(MAKE) test
	@echo "$(GREEN)✓ Development workflow completed!$(NC)"

ci: ## Run CI-like tests locally
	@echo "$(BLUE)Running CI-like tests locally...$(NC)"
	@$(MAKE) clean
	@$(MAKE) test
	@$(MAKE) docker-test
	@echo "$(GREEN)✓ CI workflow completed!$(NC)"

quick: ## Quick test run (smoke tests only)
	@echo "$(BLUE)Running quick tests...$(NC)"
	@$(MAKE) test-smoke
	@echo "$(GREEN)✓ Quick tests completed!$(NC)"

full: ## Full test suite including all test types
	@echo "$(BLUE)Running full test suite...$(NC)"
	@$(MAKE) test-smoke
	@$(MAKE) test-regression
	@$(MAKE) test-performance
	@$(MAKE) test-security
	@echo "$(GREEN)✓ Full test suite completed!$(NC)"

# Information
# ===========

info: ## Show project information
	@echo "$(CYAN)JSONPlaceholder API Testing Framework$(NC)"
	@echo "$(CYAN)=====================================$(NC)"
	@echo ""
	@echo "$(YELLOW)Project Structure:$(NC)"
	@echo "  src/          - Source code"
	@echo "  tests/        - Test suites"
	@echo "  testdata/     - Test data and fixtures"
	@echo "  reports/      - Test reports"
	@echo ""
	@echo "$(YELLOW)Environment:$(NC)"
	@echo "  Python: $(shell $(PYTHON) --version 2>/dev/null || echo 'Not found')"
	@echo "  Pip: $(shell $(PIP) --version 2>/dev/null || echo 'Not found')"
	@echo "  Docker: $(shell docker --version 2>/dev/null || echo 'Not found')"
	@echo ""
	@echo "$(YELLOW)Configuration:$(NC)"
	@echo "  API URL: $${JSONPLACEHOLDER_BASE_URL:-https://jsonplaceholder.typicode.com}"
	@echo "  Timeout: $${JSONPLACEHOLDER_TIMEOUT:-30000}ms"
	@echo "  Log Level: $${JSONPLACEHOLDER_LOG_LEVEL:-INFO}"

status: ## Show current status
	@echo "$(CYAN)Current Status$(NC)"
	@echo "$(CYAN)==============$(NC)"
	@echo ""
	@echo "$(YELLOW)Reports Directory:$(NC)"
	@ls -la $(REPORTS_DIR)/ 2>/dev/null || echo "  No reports found"
	@echo ""
	@echo "$(YELLOW)Docker Containers:$(NC)"
	@docker ps --filter "name=$(CONTAINER_NAME)" --filter "name=$(MOCK_CONTAINER)" --format "table {{.Names}}\t{{.Status}}\t{{.Ports}}" 2>/dev/null || echo "  No containers running"
	@echo ""
	@echo "$(YELLOW)Environment Variables:$(NC)"
	@env | grep "JSONPLACEHOLDER\|TEST_" | sort || echo "  No environment variables set"
