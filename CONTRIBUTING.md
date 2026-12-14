
# Contributing to MAYOMABO

Thank you for your interest in MAYOMABO.

This document defines the contribution guidelines, development
workflow and quality standards for the project.

## 1. Project governance

MAYOMABO is developed and maintained by
Nucleon System Software Labs (NSS Labs).

GitHub is the primary repository and the central platform for
project development, issue tracking and contributions.

GitLab is intended to serve as a mirror of the primary repository.

## 2. Development principles

All contributions should follow these principles:

- Keep the code readable and maintainable.
- Prefer simplicity over unnecessary complexity.
- Follow the separation of concerns principle.
- Avoid unnecessary dependencies.
- Document important technical decisions.
- Maintain consistency with the project architecture.
- Consider security and privacy at every stage.
- Preserve backward compatibility whenever possible.
- Provide appropriate tests for new functionality.

### 2.1. Project language

English is the official language of the MAYOMABO project.

All project-related content must be written in English, including:

- File and directory names.
- Project documentation and README files.
- Functional and technical specifications.
- Architecture Decision Records (ADRs).
- Source code identifiers.
- Code comments and docstrings.
- Configuration file comments and project-defined identifiers.
- Test names and descriptions.
- Branch names.
- Commit messages.
- Issues and pull requests.
- Release notes and changelog entries.

Use clear, consistent and technically accurate English.

American English is the preferred spelling convention.

Project-specific terminology must remain consistent across
the source code, documentation and development resources.

Existing identifiers and references must be preserved when
translating or updating documentation.

Exceptions to the English language convention include:

- User interface translations and localization resources.
- Language-specific test fixtures and synthetic datasets.
- User-generated content.
- External quotations and references.
- Identifiers required by external standards, libraries or APIs.

These exceptions must not compromise the consistency of
the project's internal documentation and technical conventions.

## 3. Development workflow

Before starting significant changes:

1. Review the existing documentation.
2. Check existing issues and related discussions.
3. Define the scope and objectives of the changes.
4. Create a dedicated branch when appropriate.
5. Implement and document the changes.
6. Run the relevant tests and quality checks.
7. Review the changes before submitting them.
8. Open a pull request when required.

## 4. Branch naming conventions

The `main` branch represents the primary project branch.

Dedicated branches should use descriptive names.

Recommended prefixes:

| Prefix | Purpose |
| --- | --- |
| `feature/` | New functionality |
| `fix/` | Bug fixes |
| `docs/` | Documentation changes |
| `refactor/` | Code restructuring |
| `test/` | Test development |
| `chore/` | Maintenance and configuration |
| `security/` | Security improvements |
| `research/` | Research and experimentation |
| `release/` | Release preparation |

Examples:

- `feature/gmail-authentication`
- `feature/email-classification`
- `fix/inventory-pagination`
- `docs/functional-specifications`
- `refactor/classification-engine`
- `test/migration-rollback`

## 5. Commit message conventions

The project follows the Conventional Commits specification.

Commit messages should use the following format:

    <type>(<optional scope>): <description>

Recommended commit types:

| Type | Purpose |
| --- | --- |
| `feat` | New functionality |
| `fix` | Bug fixes |
| `docs` | Documentation changes |
| `style` | Formatting changes without behavioral impact |
| `refactor` | Code restructuring |
| `perf` | Performance improvements |
| `test` | Adding or updating tests |
| `build` | Build system or dependency changes |
| `ci` | Continuous integration changes |
| `chore` | General maintenance |
| `revert` | Reverting previous changes |

Examples:

    feat(gmail): implement OAuth authentication
    fix(inventory): handle pagination errors
    docs: add functional specifications
    refactor(classification): simplify rule evaluation
    test(migration): verify rollback operations
    chore: initialize project repository

Commit messages should:

- Be written in English.
- Use clear and concise descriptions.
- Use the imperative mood.
- Describe a coherent set of changes.
- Avoid unrelated modifications in the same commit.

## 6. Coding standards

Contributors must follow the formatting rules defined in:

- `.editorconfig`
- `.gitattributes`

Language-specific coding standards, formatting tools and linting
rules will be documented as the technology stack is established.

Code should be explicit, consistent and understandable.

Comments should explain important decisions and non-obvious
behavior rather than merely restating the code.

## 7. Documentation

Documentation is an integral part of the project.

Significant functional or technical changes should include
corresponding documentation updates.

Project documentation should be:

- Accurate.
- Structured.
- Consistent.
- Version-controlled.
- Updated alongside relevant changes.

Important architectural decisions should be recorded using
Architecture Decision Records (ADRs).

## 8. Testing and quality assurance

Contributors should provide appropriate tests for new features
and bug fixes.

Changes should not introduce regressions or compromise existing
security mechanisms.

Particular attention must be given to:

- Email classification accuracy.
- Data integrity.
- Authorization mechanisms.
- Migration safety.
- Operation traceability.
- Error handling.
- Rollback and recovery mechanisms.

## 9. Security and privacy

MAYOMABO handles potentially sensitive information.

Never commit or publish:

- Personal email content or metadata.
- Real mailbox exports.
- Email addresses belonging to users or third parties.
- Real message or thread identifiers.
- Authentication credentials.
- OAuth tokens.
- API keys.
- Private configuration files.
- Databases containing personal information.
- Logs containing sensitive information.

Use synthetic or appropriately anonymized data for development,
testing, documentation and demonstrations.

Suspected security vulnerabilities should not be disclosed
through public issues.

Security vulnerabilities should be reported privately using
the GitHub Private Vulnerability Reporting feature available
in the primary repository.

Additional security reporting procedures may be established
as the project evolves.

For more information about repository security, refer to
the [repository security documentation](./docs/security/repository-security.md).

## 10. Artificial intelligence

Artificial intelligence must be used responsibly and transparently.

AI-assisted contributions must be reviewed and validated before
being integrated into the project.

AI-generated code must meet the same quality, security,
documentation and testing requirements as manually written code.

Personal information and confidential data must not be submitted
to external AI services without appropriate authorization.

## 11. Pull requests

Pull requests should:

- Clearly describe their purpose.
- Reference related issues when applicable.
- Explain significant technical decisions.
- Include relevant documentation updates.
- Include appropriate tests.
- Identify potential risks or breaking changes.
- Contain no confidential or personal information.

## 12. License and contributions

The project license has not yet been defined.

Public repository visibility does not imply permission to reuse,
modify or redistribute the project.

External code contributions are not currently being solicited.
Contribution and licensing terms will be established before
external contributions are formally accepted.

## 13. Evolution of these guidelines

These guidelines will evolve alongside the project.

Additional development standards, technical conventions and
contribution procedures will be introduced when necessary.

---

MAYOMABO - Nucleon System Software Labs (NSS Labs).
