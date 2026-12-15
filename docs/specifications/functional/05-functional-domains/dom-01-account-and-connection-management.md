# MAYOMABO - DOM-01 - Account and Connection Management

[Functional Requirements](../05-functional-requirements.md)

### 4.1. DOM-01 - Account and Connection Management

#### 4.1.1. Purpose

This domain enables MAYOMABO to access email accounts
in a secure, controlled and transparent manner.

It encompasses account management, authorization management,
connection monitoring and adaptation to the capabilities
of supported email service providers.

#### 4.1.2. Account Connection and Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-001 | Account Connection | Enable the user to connect an existing email account. |
| FCT-002 | Account Identification | Identify the connected account and its provider. |
| FCT-003 | Account Overview | Display the accounts registered in MAYOMABO. |
| FCT-004 | Multiple Account Management | Enable the connection of multiple distinct accounts. |
| FCT-005 | Active Account Selection | Select the account on which to work. |
| FCT-006 | Account Customization | Assign a name, description or visual identifier to each account. |
| FCT-007 | Account Disconnection | Terminate the connection between MAYOMABO and an email account. |
| FCT-008 | Account Removal | Remove an account from MAYOMABO without deleting the account at its provider. |

#### 4.1.3. Authorization Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-009 | Authorization Presentation | Inform the user of the requested access permissions and their purpose. |
| FCT-010 | Authorization Overview | Display the authorizations that have actually been granted. |
| FCT-011 | Progressive Authorization | Request additional access permissions only when they become necessary. |
| FCT-012 | Authorization Modification | Enable authorizations to evolve within the limitations imposed by the provider. |
| FCT-013 | Access Revocation | Enable or facilitate the revocation of granted authorizations. |
| FCT-014 | Authorization Verification | Verify that available access permissions allow the intended operations. |

#### 4.1.4. Connection Status and Monitoring

| ID | Feature | Description |
| --- | --- | --- |
| FCT-015 | Connection Verification | Verify that the account remains accessible. |
| FCT-016 | Connection Status Overview | Inform the user of the current status of each connection. |
| FCT-017 | Connection Restoration | Enable reconnection of an account whose access has expired or been interrupted. |
| FCT-018 | Connection Error Management | Identify connection issues and guide the user toward their resolution. |
| FCT-019 | Connection History | Provide access to significant events related to connections and authorizations. |

#### 4.1.5. Email Service Provider Management

| ID | Feature | Description |
| --- | --- | --- |
| FCT-020 | Provider Selection | Select a supported email service provider. |
| FCT-021 | Capability Identification | Identify the operations supported by the provider. |
| FCT-022 | Functional Adaptation | Adapt available features to the capabilities and authorizations of the account. |
| FCT-023 | Limitation Disclosure | Inform the user of restrictions specific to their provider. |

#### 4.1.6. Authorization Model

MAYOMABO must distinguish between two complementary
levels of authorization.

| Level | Authorization Type | Description |
| --- | --- | --- |
| 1 | Provider Authorizations | Determine what MAYOMABO is technically permitted to do within the email service. |
| 2 | Internal MAYOMABO Authorizations | Determine what the user actually authorizes MAYOMABO to do. |

An intended operation may only be executed when both
authorization levels permit it and all applicable
protection conditions are satisfied.

Provider authorizations establish the external boundaries
within which MAYOMABO may operate.

Internal authorizations may further restrict these boundaries
but must never extend them.

For example, even if an email service provider technically
allows MAYOMABO to move messages to the trash, the application
must abstain from performing this operation if the user
has prohibited it in the application configuration.

The authorization model remains subject to the applicable
fundamental protections defined in the
[Business Rules](../06-business-rules.md) document.

#### 4.1.7. Operating Principles

The following operating principles apply to this domain:

1. An email account and a MAYOMABO user account are distinct
   concepts.

2. The data, rules, histories and authorizations associated
   with each account must be capable of being isolated.

3. Connecting an email account does not constitute general
   authorization to perform modifications.

4. Authorizations granted by the provider must be distinguished
   from authorizations defined within MAYOMABO.

5. Disconnecting an account must prevent any new operation
   requiring access to that account.

6. Removing an account from MAYOMABO must not result in any
   modification of the remote mailbox.

7. A feature that is not supported by a provider must not
   be executable through that provider.

#### 4.1.8. User Need Traceability

The following associations reproduce the grouped traceability
relationships validated during the functional identification phase.

| Features | Associated User Needs |
| --- | --- |
| FCT-001 to FCT-003 | BSN-001, BSN-038 |
| FCT-004 to FCT-006 | BSN-039, BSN-052 |
| FCT-007 to FCT-008 | BSN-023, BSN-026, BSN-030 |
| FCT-009 to FCT-014 | BSN-022, BSN-023, BSN-024, BSN-025, BSN-027, BSN-030 |
| FCT-015 to FCT-018 | BSN-020, BSN-021, BSN-038, BSN-042 |
| FCT-019 | BSN-027, BSN-033 |
| FCT-020 to FCT-023 | BSN-038, BSN-041, BSN-051, BSN-055 |

These associations represent relationships between groups
of features and identified user needs.

They do not necessarily imply that every feature within
a group individually addresses every associated user need.

Individual traceability relationships are maintained in the
[Traceability](../10-traceability.md) document.

#### 4.1.9. Scope and Implementation Boundaries

The features identified within DOM-01 describe the overall
target scope of this functional domain.

They do not necessarily belong to the MVP.

The initial release scope, implementation priorities
and release-specific restrictions are defined in the
[MVP and Roadmap](../09-mvp-and-roadmap.md) document.

Account removal, account disconnection, access revocation
and local data erasure must remain distinct operations.

The applicable local data retention and erasure requirements
are defined in the related business rules and non-functional
requirements.

The identification of these features does not impose
a specific authentication protocol, storage mechanism,
provider integration library or implementation technology.

#### 4.1.10. Domain Summary

| Feature Family | Identifier Range | Features |
| --- | --- | ---: |
| Account Connection and Management | FCT-001 to FCT-008 | 8 |
| Authorization Management | FCT-009 to FCT-014 | 6 |
| Connection Status and Monitoring | FCT-015 to FCT-019 | 5 |
| Email Service Provider Management | FCT-020 to FCT-023 | 4 |
| **Total** | **FCT-001 to FCT-023** | **23** |

