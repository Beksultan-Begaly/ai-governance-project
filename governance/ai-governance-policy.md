
# AI Governance Policy

## 1. Purpose and Scope
The AI chatbot provides general customer support.
It must operate safely and responsibly.
It must not independently make high-risk decisions.

## 2. Data Protection
Email addresses and phone numbers are detected
and masked before requests are sent to the AI model.
API keys must be stored in environment variables.
Sensitive information must not be stored in audit logs.

## 3. Human Oversight
Requests involving loans, credit, investments,
medical diagnoses and other sensitive decisions
require human review.
Such requests receive the PENDING_REVIEW status
and are not forwarded to the AI model.

## 4. Transparency
Users are informed that responses are AI-generated.
AI responses may contain errors and should be
verified before making important decisions.

## 5. Audit Logging
The application records the following events:
- USER_REQUEST_RECEIVED
- PII_MASKED
- HUMAN_REVIEW_REQUESTED
- AI_RESPONSE_GENERATED
- GOVERNANCE_CONTROL_TRIGGERED
- AI_REQUEST_FAILED

All events include UTC timestamps.
Personal information and API keys are not logged.

## 6. Incident Reporting
Governance and security incidents must be reported
to the system administrator or governance manager.
Audit logs should be reviewed to investigate incidents
and implement corrective actions.

## 7. Limitations
PII detection uses regular expressions.
Human review uses keyword-based detection.
These controls are educational prototypes and
do not guarantee full regulatory compliance.
