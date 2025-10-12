# Contributing to Moodify

First off, thank you for considering contributing to Moodify! It's people like you that make Moodify such a great tool.

## Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

## How Can I Contribute?

### Reporting Bugs

This section guides you through submitting a bug report for Moodify. Following these guidelines helps maintainers and the community understand your report, reproduce the behavior, and find related reports.

**Before Submitting A Bug Report**
- Check the [issues](https://github.com/BHARTIYAYASH/Moodify/issues) to see if the problem has already been reported.
- Perform a cursory search to see if the problem has already been reported.

**How Do I Submit A (Good) Bug Report?**
Bugs are tracked as GitHub issues. Create an issue and provide the following information:
- Use a clear and descriptive title
- Describe the exact steps which reproduce the problem
- Provide specific examples to demonstrate the steps
- Describe the behavior you observed after following the steps
- Explain which behavior you expected to see instead and why
- Include screenshots if possible
- Note your operating system, Python version, and Moodify version

### Suggesting Enhancements

This section guides you through submitting an enhancement suggestion for Moodify, including completely new features and minor improvements to existing functionality.

**Before Submitting An Enhancement Suggestion**
- Check the [issues](https://github.com/BHARTIYAYASH/Moodify/issues) to see if the enhancement has already been suggested.
- Perform a cursory search to see if the enhancement has already been suggested.

**How Do I Submit A (Good) Enhancement Suggestion?**
Enhancement suggestions are tracked as GitHub issues. Create an issue and provide the following information:
- Use a clear and descriptive title
- Provide a step-by-step description of the suggested enhancement
- Provide specific examples to demonstrate the steps
- Describe the current behavior and explain which behavior you expected to see instead
- Explain why this enhancement would be useful to most Moodify users

### Pull Requests

The process described here has several goals:
- Maintain Moodify's quality
- Fix problems that are important to users
- Engage the community in working toward the best possible Moodify
- Enable a sustainable system for Moodify's maintainers to review contributions

Please follow these steps to have your contribution considered by the maintainers:

1. Follow all instructions in [the template](PULL_REQUEST_TEMPLATE.md)
2. Follow the [styleguides](#styleguides)
3. After you submit your pull request, verify that all status checks are passing

While the prerequisites above must be satisfied prior to having your pull request reviewed, the reviewer(s) may ask you to complete additional design work, tests, or other changes before your pull request can be ultimately accepted.

## Styleguides

### Git Commit Messages

- Use the present tense ("Add feature" not "Added feature")
- Use the imperative mood ("Move cursor to..." not "Moves cursor to...")
- Limit the first line to 72 characters or less
- Reference issues and pull requests liberally after the first line

### Python Styleguide

All Python code must adhere to [PEP 8](https://www.python.org/dev/peps/pep-0008/).

### Documentation Styleguide

- Use [Markdown](https://daringfireball.net/projects/markdown/) for documentation
- Reference functions and classes with backticks: `function_name()`
- Use relative links when referencing files in the repository

## Additional Notes

### Issue and Pull Request Labels

This section lists the labels we use to help us track and manage issues and pull requests.

#### Type of Issue and Issue State

- `bug` - Issues that are bugs
- `enhancement` - Issues that are feature requests
- `documentation` - Issues that are documentation related
- `question` - Issues that are questions
- `help wanted` - Issues that need assistance
- `good first issue` - Good for newcomers

#### Pull Request Labels

- `work in progress` - Pull requests that are not ready for review
- `needs review` - Pull requests that need review
- `needs testing` - Pull requests that need testing

## Getting Started

1. Fork the repository on GitHub
2. Clone your fork locally
3. Create a branch for your changes
4. Make your changes
5. Commit your changes
6. Push your changes to your fork
7. Submit a pull request

## Development Setup

1. Create a virtual environment
2. Install dependencies: `pip install -r requirements.txt`
3. Run tests: `python -m testing.test_moodify`
4. Make your changes
5. Run tests again to ensure nothing is broken

## Testing

Before submitting a pull request, please make sure:
1. All existing tests pass
2. New functionality is covered by tests
3. The code follows PEP 8 style guidelines

Run the test suite:
```bash
python -m testing.test_moodify
```

Thank you for contributing to Moodify!