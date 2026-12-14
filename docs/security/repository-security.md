# Repository Security

## 1. Overview

This document describes the repository security configuration implemented for MAYOMABO (Manage Your Mailbox), a project developed by Nucleon System Software Labs.

The objectives of this configuration are to:

- Protect the integrity of the source code.
- Prevent accidental or unauthorized modifications.
- Reduce the risk of sensitive information exposure.
- Detect known dependency vulnerabilities.
- Maintain a secure and automated repository synchronization process.
- Ensure that the security configuration remains documented and reproducible.

## 2. Repository Architecture

| Platform | Repository | Role |
|---|---|---|
| GitHub | Nucle0n/mayomabo | Primary repository |
| GitLab | nss-labs/mayomabo | Mirror repository |

GitHub is the primary source of truth for the project.

GitLab provides a secondary copy of the repository and additional security analysis capabilities.

Synchronization is unidirectional, from GitHub to GitLab.

## 3. GitHub Branch Protection

The `main` branch is protected by a repository ruleset named `Protect main`.

| Setting | Configuration |
|---|---|
| Enforcement status | Active |
| Target branch | main |
| Bypass list | Empty |
| Restrict deletions | Enabled |
| Block force pushes | Enabled |
| Require pull requests | Disabled |
| Require status checks | Disabled |
| Require signed commits | Disabled |
| Require linear history | Disabled |

Direct pushes remain permitted for authorized contributors during the initial development phase.

Additional restrictions may be introduced as the project matures.

## 4. GitHub Security Configuration

### 4.1. Vulnerability Reporting

Private vulnerability reporting is enabled to allow security vulnerabilities to be reported confidentially.

### 4.2. Dependency Security

| Feature | Status |
|---|---|
| Dependency graph | Enabled |
| Automatic dependency submission | Disabled |
| Dependabot alerts | Enabled |
| Malware alerts | Enabled |
| Dependabot security updates | Enabled |
| Grouped security updates | Enabled |
| Dependabot version updates | Not configured |

Dependabot automatic alert dismissal rules are disabled.

Security alerts must be reviewed before being dismissed.

### 4.3. Secret Protection

| Feature | Status |
|---|---|
| Secret scanning | Enabled |
| Push protection | Enabled |

Credentials, API keys, authentication tokens, private SSH keys and other sensitive information must never be committed to the repository.

### 4.4. Future Security Measures

The following measures will be evaluated during subsequent development phases:

- CodeQL analysis.
- Automated dependency version updates.
- Mandatory automated security checks.
- Static application security testing.
- Additional application-specific security controls.

## 5. GitLab Repository Protection

The `main` branch is protected using a dedicated branch rule.

| Setting | Configuration |
|---|---|
| Target branch | main |
| Allowed to merge | No one |
| Allowed to push and merge | Dedicated mirror deploy key |
| Allow force push | Disabled |

The deploy key named `MAYOMABO - GitHub Actions Mirror` is authorized to update the protected branch.

Direct modifications to the GitLab mirror must be avoided.

## 6. Automated Repository Synchronization

### 6.1. GitHub Actions Workflow

Configuration file:

`.github/workflows/gitlab-mirror.yml`

The workflow is triggered by:

- Branch pushes.
- Tag pushes.
- Manual workflow execution.

The workflow clones the GitHub repository and pushes its branches and tags to GitLab.

Force pushes and automatic deletion of remote branches or tags are not performed.

### 6.2. SSH Authentication

Repository synchronization uses a dedicated ED25519 SSH key pair.

| Component | Storage |
|---|---|
| Public key | GitLab repository deploy keys |
| Private key | GitHub Actions repository secrets |
| GitHub secret name | GITLAB_MIRROR_SSH_KEY |

The deploy key has write permissions.

SSH host verification is enabled using a predefined GitLab host key.

The private key is temporarily installed in the GitHub Actions runner environment and removed during workflow cleanup.

The original local private key was deleted after successful synchronization validation.

### 6.3. Credential Management

The synchronization key must not be reused for personal authentication or unrelated repositories.

If the key is compromised, it must be revoked and replaced immediately.

The GitLab deploy key currently has no expiration date. Periodic credential rotation should be considered.

## 7. GitLab CI/CD Security

### 7.1. Pipeline Secret Detection

Configuration file:

`.gitlab-ci.yml`

The pipeline includes the official GitLab Secret Detection template:

```yaml
stages:
  - test

include:
  - template: Jobs/Secret-Detection.gitlab-ci.yml
```

The analyzer scans repository changes for potentially exposed secrets and generates a JSON security report.

Report filename:

`gl-secret-detection-report.json`

### 7.2. CI/CD Variable Restrictions

| Setting | Configuration |
|---|---|
| Minimum role to use pipeline variables | No one allowed |
| Merge request access to protected variables and runners | Disabled |
| Display manually defined pipeline variables | Disabled |
| Project CI/CD variables | None |
| Inherited group CI/CD variables | None |

Manual pipeline variables are disabled by default.

Temporary exceptions must be explicitly authorized and removed after use.

### 7.3. Historical Secret Detection

A full historical scan can be performed by temporarily allowing the project Owner to define manual pipeline variables and running a pipeline with:

| Variable | Value |
|---|---|
| SECRET_DETECTION_HISTORIC_SCAN | true |

After the scan, the minimum role to use pipeline variables must be restored to `No one allowed`.

## 8. Initial Security Validation

Validation date: 2026-12-14.

### 8.1. Repository Synchronization

Automatic synchronization between GitHub and GitLab was successfully tested.

Matching branch commit hashes were verified after branch protection was configured.

### 8.2. Incremental Secret Detection

| Metric | Result |
|---|---|
| Pipeline ID | 3194860559 |
| Job ID | 18941467912 |
| Commits scanned | 1 |
| Secrets detected | 0 |
| Pipeline status | Passed |

### 8.3. Historical Secret Detection

| Metric | Result |
|---|---|
| Pipeline ID | 3195048412 |
| Job ID | 18942880485 |
| Fetch strategy | FetchAll |
| Commits scanned | 4 |
| Data scanned | 21,814 bytes |
| Secrets detected | 0 |
| Report generation | Successful |
| Job duration | 22 seconds |
| Pipeline status | Passed |

## 9. Security Limitations

The implemented security controls reduce risks but do not guarantee the complete absence of vulnerabilities or sensitive information.

Secret detection tools rely on predefined detection rules and may not identify every type of sensitive information.

GitLab Pipeline Secret Detection operates after repository changes have been pushed. It does not replace preventive controls.

The GitLab mirror is not an immutable or independent backup.

Branch protection and repository security settings must be reviewed periodically.

## 10. Maintenance

This document must be updated whenever repository security settings, authentication mechanisms, synchronization workflows or security analysis configurations are modified.

Security controls must evolve alongside the project architecture and development lifecycle.
