# Contributing to ROSIX Python

Thank you for your interest in contributing to ROSIX Python! This document provides guidelines for contributing to the project.

## Getting Started

1. Fork the repository
2. Clone your fork: `git clone https://github.com/your-username/rosix-python.git`
3. Create a new branch: `git checkout -b feature/your-feature-name`
4. Install development dependencies: `pip install -e ".[dev]"`

## Development Setup

### Prerequisites

- Python 3.8 or higher
- pip
- git

### Installation

```bash
# Clone the repository
git clone https://github.com/uos-projects/rosix-python.git
cd rosix-python

# Install in development mode
pip install -e ".[dev]"

# Run tests
python -m pytest tests/
```

## Code Style

We follow Python best practices and use the following tools:

- **Black** for code formatting
- **Flake8** for linting
- **MyPy** for type checking
- **Pytest** for testing

### Running Code Quality Checks

```bash
# Format code
black rosix/ tests/ examples/

# Lint code
flake8 rosix/ tests/ examples/

# Type check
mypy rosix/

# Run tests
pytest tests/
```

## Contributing Guidelines

### 1. Code Style

- Follow PEP 8 style guidelines
- Use type hints for all function parameters and return values
- Write docstrings for all public functions and classes
- Use meaningful variable and function names

### 2. Testing

- Write tests for all new functionality
- Ensure all tests pass before submitting
- Aim for high test coverage
- Include both unit tests and integration tests

### 3. Documentation

- Update documentation for any new features
- Include examples in docstrings
- Update README.md if necessary
- Add type hints and docstrings to all public APIs

### 4. Commit Messages

Use clear, descriptive commit messages:

```
feat: add new AI agent planning capabilities
fix: resolve resource handle validation issue
docs: update API documentation
test: add tests for stream processing
```

## Pull Request Process

1. **Fork and Clone**: Fork the repository and clone your fork
2. **Create Branch**: Create a feature branch from `main`
3. **Make Changes**: Implement your changes with tests
4. **Run Checks**: Ensure all code quality checks pass
5. **Submit PR**: Create a pull request with a clear description

### Pull Request Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Breaking change
- [ ] Documentation update

## Testing
- [ ] Tests pass locally
- [ ] New tests added for new functionality
- [ ] All existing tests still pass

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] No breaking changes (or clearly documented)
```

## Development Workflow

### 1. Feature Development

```bash
# Create feature branch
git checkout -b feature/your-feature-name

# Make changes
# ... implement feature ...

# Run tests
pytest tests/

# Format code
black rosix/ tests/

# Commit changes
git add .
git commit -m "feat: add your feature"

# Push branch
git push origin feature/your-feature-name
```

### 2. Bug Fixes

```bash
# Create bugfix branch
git checkout -b fix/issue-description

# Fix the bug
# ... implement fix ...

# Add tests
# ... add test cases ...

# Run tests
pytest tests/

# Commit fix
git add .
git commit -m "fix: resolve issue description"

# Push branch
git push origin fix/issue-description
```

## Testing Guidelines

### Unit Tests

- Test individual functions and methods
- Mock external dependencies
- Test edge cases and error conditions
- Aim for 90%+ code coverage

### Integration Tests

- Test component interactions
- Test end-to-end workflows
- Test with real data when possible

### Test Structure

```python
class TestFeatureName(unittest.TestCase):
    """Test cases for feature name."""
    
    def setUp(self):
        """Set up test fixtures."""
        pass
    
    def test_specific_functionality(self):
        """Test specific functionality."""
        # Arrange
        # Act
        # Assert
        pass
    
    def test_error_conditions(self):
        """Test error handling."""
        # Test error cases
        pass
```

## Documentation Guidelines

### API Documentation

- Use Google-style docstrings
- Include parameter descriptions
- Include return value descriptions
- Include usage examples
- Include type hints

### Example Docstring

```python
def rosix_open(uri: str, mode: str) -> ResourceHandle:
    """
    Open or create a resource reference.
    
    Args:
        uri: Resource URI (e.g., "sensor://temperature/room1")
        mode: Access mode (r, w, rw, a, c, x)
        
    Returns:
        Resource handle on success
        
    Raises:
        InvalidParameterError: If URI or mode is invalid
        ResourceNotFoundError: If resource doesn't exist and mode doesn't create
        PermissionDeniedError: If access is denied
        
    Example:
        >>> handle = rosix_open("sensor://temperature/room1", "r")
        >>> print(f"Resource handle: {handle}")
        Resource handle: 1
    """
```

## Release Process

### Version Numbering

We follow [Semantic Versioning](https://semver.org/):

- **MAJOR**: Breaking changes
- **MINOR**: New features (backward compatible)
- **PATCH**: Bug fixes (backward compatible)

### Release Checklist

- [ ] All tests pass
- [ ] Documentation updated
- [ ] Version number updated
- [ ] CHANGELOG.md updated
- [ ] Release notes prepared

## Community Guidelines

### Code of Conduct

- Be respectful and inclusive
- Focus on constructive feedback
- Help others learn and grow
- Follow the project's coding standards

### Getting Help

- Check existing issues and discussions
- Ask questions in GitHub Discussions
- Join our community chat (if available)
- Read the documentation thoroughly

## License

By contributing to ROSIX Python, you agree that your contributions will be licensed under the same license as the project (MIT License).

## Thank You

Thank you for contributing to ROSIX Python! Your contributions help make resource-oriented computing more accessible and powerful for everyone.
