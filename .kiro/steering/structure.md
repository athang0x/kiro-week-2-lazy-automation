# Project Structure

## Current Organization

```
lazy-automation/
├── .git/           # Git repository
└── .kiro/          # Kiro AI assistant configuration
    └── steering/   # AI guidance documents
```

## Recommended Structure

As the project develops, consider organizing code with clear separation of concerns:

```
lazy-automation/
├── src/            # Source code
├── tests/          # Test files
├── docs/           # Documentation
├── examples/       # Usage examples
├── scripts/        # Utility scripts
└── config/         # Configuration files
```

## Conventions

### File Organization

- Keep related functionality grouped together
- Separate core logic from configuration
- Place tests adjacent to or mirroring source structure

### Naming Conventions

- Use clear, descriptive names for files and directories
- Follow language-specific conventions (snake_case for Python, camelCase for JavaScript, etc.)
- Prefix test files appropriately (test_*, *.test.*, *_test.*, etc.)

### Documentation

- Include README.md at project root
- Document public APIs and interfaces
- Provide examples for common use cases
- Keep inline comments focused on "why" not "what"
