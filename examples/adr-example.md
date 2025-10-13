---
# Jira/Confluence Metadata
confluence:
  space: HSBCSPEC
  parent: Architecture Decision Records
  labels: [adr, architecture, decision, cloud, gcp]

jira:
  project: HSBC
  issue_type: Task
  components: [Architecture]
  labels: [adr, architecture, infrastructure]
  custom_fields:
    deliverable: "D1.0"
    work_package: "WP0"

# Document Metadata
title: "ADR-001: Google Cloud Platform as Primary Cloud Provider"
status: accepted
version: 1.0
author: Architecture Team
created: 2025-09-15
last_updated: 2025-09-20
reviewers: [CTO, Technical Lead, Security Officer, Finance Director]
related_docs:
  - specifications/architecture/system-overview
  - specifications/features/client-document-inventory
supersedes: []
superseded_by: []
---

# ADR-001: Google Cloud Platform as Primary Cloud Provider

**Status:** Accepted

**Date:** 2025-09-20

**Decision Makers:**
- Chief Technology Officer (CTO)
- Technical Lead - Prive
- IT Director - HSBC
- Security Officer - HSBC
- Finance Director - HSBC

---

## Context and Problem Statement

The HSBC Client Portal MVP requires a cloud infrastructure platform to host the application, manage data storage, provide compute resources, and integrate with existing HSBC systems. The platform must support:

- Secure, compliant hosting for financial services applications
- Integration with HSBC's existing identity and security infrastructure
- Scalable compute and storage resources
- Data residency requirements (Hong Kong/Asia Pacific)
- Cost-effective operations within project budget
- Rapid development and deployment capabilities
- Long-term supportability and vendor relationship

HSBC has existing relationships with multiple cloud providers but has not standardized on a single platform for all applications. This decision will establish the cloud platform for the Client Portal MVP and potentially influence future portal implementations.

### Key Considerations

- **Regulatory Compliance:** Must meet HKMA (Hong Kong Monetary Authority) requirements for financial services
- **Data Residency:** Data must remain in Hong Kong or approved jurisdictions
- **Security:** Must support enterprise-grade security controls and audit requirements
- **Integration:** Must integrate with HSBC's OpenAM, Entra ID, and internal APIs
- **Cost:** Three-year total cost of ownership (TCO) must fit within $500K budget
- **Team Skills:** Development team has experience with multiple cloud platforms

---

## Decision Drivers

### Technical Drivers

- **Performance:** Low-latency access for users in Hong Kong and Asia Pacific region
- **Scalability:** Auto-scaling to handle variable load (50-500 concurrent users)
- **Security:** Enterprise security controls including encryption, IAM, network isolation
- **Maintainability:** Managed services to reduce operational overhead
- **Integration:** Strong API connectivity and hybrid cloud capabilities

### Business Drivers

- **Cost:** Predictable pricing within budget constraints ($500K over 3 years)
- **Time-to-Market:** Platform must support rapid MVP development (4-month timeline)
- **Vendor Lock-in:** Acceptable if benefits outweigh risks, but minimize where possible
- **Team Skills:** Team has GCP experience from previous projects
- **Compliance:** Must support SOC 2, ISO 27001, and HKMA requirements

---

## Considered Options

### Option 1: Google Cloud Platform (GCP)

**Description:** Use GCP as the primary cloud provider, leveraging services including Compute Engine, Cloud Run, CloudSQL, Cloud Storage, GKE, and managed networking/security services.

**Pros:**
- ✅ Strong presence in Hong Kong with asia-east2 region (low latency)
- ✅ Excellent managed services reducing operational overhead (Cloud Run, CloudSQL, GKE)
- ✅ Competitive pricing with sustained use discounts and committed use contracts
- ✅ Strong Kubernetes support (GKE is industry-leading)
- ✅ Team has prior GCP experience from recent projects
- ✅ Excellent data analytics capabilities (BigQuery, Dataflow) for future expansion
- ✅ Strong security posture with granular IAM, VPC Service Controls, Cloud Armor
- ✅ Good API management (Apigee, Cloud Endpoints)
- ✅ Three-year TCO estimate: $420K (within budget)

**Cons:**
- ❌ Smaller market share than AWS (potential concerns about long-term viability)
- ❌ Some enterprise support response times slightly slower than Azure
- ❌ Fewer third-party integrations compared to AWS
- ❌ HSBC has less organizational experience with GCP compared to Azure

**Cost Estimate:**
- Compute (Cloud Run + GKE): $120K over 3 years
- Storage (CloudSQL + Cloud Storage): $150K over 3 years
- Networking (Load Balancer, VPN): $80K over 3 years
- Other services (monitoring, security): $70K over 3 years
- **Total: $420K**

**Implementation Effort:** Medium (6-8 weeks for initial setup)

**Risk Level:** Low-Medium

### Option 2: Microsoft Azure

**Description:** Use Azure as the primary cloud provider, leveraging Azure App Service, Azure SQL Database, Blob Storage, AKS, and Azure's enterprise integration services.

**Pros:**
- ✅ HSBC has existing enterprise agreement with Microsoft
- ✅ Excellent integration with Entra ID (Azure AD) and Office 365
- ✅ Strong hybrid cloud capabilities for HSBC on-premises integration
- ✅ Mature enterprise support and account management
- ✅ Comprehensive compliance certifications (SOC 2, ISO 27001, HKMA approved)
- ✅ Strong presence in Asia Pacific (Southeast Asia region)
- ✅ Good Windows/.NET support (if needed in future)

**Cons:**
- ❌ Higher pricing compared to GCP (estimated 25% more expensive)
- ❌ Southeast Asia region (Singapore) has slightly higher latency to Hong Kong than GCP asia-east2
- ❌ More complex pricing model with higher operational costs
- ❌ Team has less recent experience with Azure
- ❌ Some managed services less mature than GCP equivalents
- ❌ Three-year TCO estimate: $580K (exceeds budget by $80K)

**Cost Estimate:**
- Compute (App Service + AKS): $160K over 3 years
- Storage (SQL Database + Blob Storage): $210K over 3 years
- Networking: $110K over 3 years
- Other services: $100K over 3 years
- **Total: $580K (16% over budget)**

**Implementation Effort:** Medium (6-8 weeks for initial setup)

**Risk Level:** Low

### Option 3: Amazon Web Services (AWS)

**Description:** Use AWS as the primary cloud provider, leveraging EC2, ECS/EKS, RDS, S3, and AWS's extensive service catalog.

**Pros:**
- ✅ Largest market share and most mature cloud platform
- ✅ Most comprehensive service catalog (200+ services)
- ✅ Strong presence in Hong Kong and Asia Pacific
- ✅ Extensive third-party integrations and marketplace
- ✅ Excellent documentation and community support
- ✅ Strong security services (GuardDuty, Security Hub, WAF)
- ✅ Mature Kubernetes support (EKS)

**Cons:**
- ❌ Complex pricing model, difficult to predict costs
- ❌ Higher operational complexity due to more configuration required
- ❌ Team has least recent experience with AWS
- ❌ Managed services require more hands-on management than GCP equivalents
- ❌ Three-year TCO estimate: $550K (exceeds budget by $50K)
- ❌ Steeper learning curve for team

**Cost Estimate:**
- Compute (ECS + EKS): $150K over 3 years
- Storage (RDS + S3): $190K over 3 years
- Networking: $110K over 3 years
- Other services: $100K over 3 years
- **Total: $550K (10% over budget)**

**Implementation Effort:** High (8-10 weeks due to team learning curve)

**Risk Level:** Medium (due to team inexperience)

---

## Decision Outcome

**Chosen Option:** Google Cloud Platform (GCP)

**Rationale:**

After careful evaluation, we selected GCP as the primary cloud provider for the following reasons:

1. **Cost Efficiency:** GCP's three-year TCO of $420K fits comfortably within our $500K budget, providing $80K cushion for unexpected costs. Azure and AWS both exceed budget.

2. **Technical Fit:** GCP's managed services (Cloud Run, GKE, CloudSQL) align perfectly with our microservices architecture and reduce operational overhead. The team can focus on application development rather than infrastructure management.

3. **Regional Presence:** GCP's asia-east2 region (Hong Kong) provides the lowest latency for our primary user base and meets data residency requirements without compromise.

4. **Team Experience:** Our development team has recent, successful experience with GCP from similar projects, reducing implementation risk and accelerating time-to-market.

5. **Kubernetes Leadership:** GCP's GKE is the most mature managed Kubernetes offering, which is critical for our containerized microservices architecture.

6. **Security Capabilities:** GCP provides enterprise-grade security controls including VPC Service Controls, Cloud Armor, and granular IAM that meet HSBC's security requirements.

While Azure offers stronger integration with existing Microsoft infrastructure and AWS provides the most comprehensive service catalog, neither justifies the additional cost and implementation time given our specific requirements and constraints.

### Consequences

**Positive Consequences:**
- **Cost Savings:** $80K under budget provides contingency for scope changes
- **Faster Development:** Team's GCP experience accelerates MVP delivery
- **Operational Efficiency:** Managed services reduce ongoing operational burden
- **Scalability:** Auto-scaling capabilities support growth without re-architecture
- **Data Analytics:** BigQuery and Dataflow position us well for future analytics requirements

**Negative Consequences / Trade-offs:**
- **Vendor Lock-in:** Some services (Cloud Run, BigQuery) are GCP-specific and would require significant refactoring to migrate
- **Organizational Knowledge:** HSBC has less organizational experience with GCP compared to Azure, requiring some knowledge building
- **Enterprise Support:** Need to establish direct relationship with Google Cloud support team
- **Market Position:** GCP's smaller market share compared to AWS may concern some stakeholders

**Risk Mitigation:**
- **Minimize Lock-in:** Use containerization (Docker/Kubernetes) and standard APIs where possible to maintain portability
- **Knowledge Transfer:** Provide GCP training for HSBC IT team and document all architectural decisions
- **Support Agreement:** Negotiate premium support tier with 24/7 coverage and dedicated technical account manager
- **Multi-Cloud Strategy:** Design data export and backup strategies that don't depend solely on GCP services

---

## Implementation Notes

### Technical Implementation

**Phase 1: Foundation (Weeks 1-2)**
- Create GCP organization and project structure
- Set up networking (VPC, subnets, Cloud NAT, VPN to HSBC network)
- Configure IAM policies and service accounts
- Set up logging and monitoring (Stackdriver)
- Establish CI/CD pipeline (Cloud Build + Artifact Registry)

**Phase 2: Core Services (Weeks 3-4)**
- Deploy CloudSQL (PostgreSQL) with high availability
- Set up Cloud Storage buckets with lifecycle policies
- Configure Cloud Run for stateless services
- Set up GKE cluster for stateful services
- Deploy Cloud Armor and configure WAF rules

**Phase 3: Integration (Weeks 5-6)**
- Set up VPN tunnel to HSBC network for SSO integration
- Configure Cloud Endpoints for API management
- Integrate with HSBC OpenAM via VPN
- Set up logging aggregation to HSBC SIEM
- Configure monitoring alerts

### Required Changes

**Infrastructure Changes:**
- GCP Organization created under HSBC billing account
- Network topology designed and implemented
- Security policies configured

**Configuration Changes:**
- Environment variables for all services
- Secret management via Secret Manager
- IAM roles and service accounts

**Documentation Updates:**
- Architecture diagrams
- Runbooks for common operations
- Disaster recovery procedures
- Cost optimization guidelines

### Migration Strategy

Not applicable - this is a greenfield project. However, design will support future migration if needed by:
- Using containerization (Docker) for all services
- Avoiding GCP-specific code in application layer
- Documenting infrastructure as code (Terraform)
- Maintaining data export capabilities

### Success Criteria

- [ ] All MVP services deployed and operational in GCP
- [ ] Integration with HSBC SSO working correctly
- [ ] Security audit passed
- [ ] Performance requirements met (API response < 300ms p95)
- [ ] Cost tracking shows we're within budget
- [ ] HSBC IT team trained on GCP operations

---

## Validation and Monitoring

### Validation Approach

**Proof of Concept (Completed 2025-09-10):**
- Deployed sample application to Cloud Run
- Integrated with test OpenAM instance
- Load tested with 500 concurrent users
- Validated costs against estimates
- Result: Successful, all requirements met

**Security Review (Completed 2025-09-18):**
- HSBC security team reviewed architecture
- Penetration testing performed
- Compliance verification (HKMA requirements)
- Result: Approved with minor recommendations implemented

**Cost Analysis:**
- Detailed TCO modeling with 3-year projection
- Comparison shopping across all three providers
- Validation with Google Cloud sales engineering
- Result: Confident in $420K estimate with $80K contingency

### Monitoring Strategy

**Metrics to Track:**
- Monthly cloud spend vs. budget
- Service availability (target: 99.9%)
- API latency (p50, p95, p99)
- Error rates by service
- Security incidents
- Cost per user

**Review Schedule:**
- Monthly: Cost review and optimization
- Quarterly: Performance review and capacity planning
- Annually: Strategic review and provider evaluation

**Success Indicators:**
- Costs remain within budget ($500K over 3 years)
- 99.9% availability SLA met
- No major security incidents
- Development velocity maintained or improved
- User satisfaction scores > 4.0/5.0

---

## Alternatives Not Chosen

| Option | Reason for Rejection |
|--------|---------------------|
| Microsoft Azure | Cost 16% over budget ($580K vs $500K), team has less recent experience, higher latency from Singapore region |
| Amazon Web Services | Cost 10% over budget ($550K), team learning curve would delay MVP, more operational complexity |
| On-Premises Hosting | Would require 12+ months for hardware procurement and data center setup, significantly higher upfront cost, doesn't support rapid iteration |
| Multi-Cloud Strategy | Adds significant complexity, increases costs, reduces team efficiency, not justified for MVP scale |

---

## Links and References

### Related ADRs

- ADR-002: Cloud Storage Strategy (will be created)
- ADR-003: Kubernetes vs. Serverless Architecture (will be created)
- ADR-004: Database Selection (will be created)

### External Resources

- [Google Cloud Platform Documentation](https://cloud.google.com/docs)
- [GCP Pricing Calculator](https://cloud.google.com/products/calculator)
- [GCP Security Best Practices](https://cloud.google.com/security/best-practices)
- [Google Cloud Compliance](https://cloud.google.com/security/compliance)
- [GCP Hong Kong Region](https://cloud.google.com/about/locations#asia-pacific)

### Internal Documents

- HSBC Technical Requirements Document (v1.0)
- HSBC Cybersecurity Standards (v2.1)
- GCP Proof of Concept Report (2025-09-10)
- Cloud Cost Analysis Spreadsheet
- Security Architecture Review Report (2025-09-18)

---

## Discussion and Feedback

### Stakeholder Feedback

**CTO** - HSBC IT
- Feedback: Concerned about organizational knowledge gap with GCP, but convinced by cost savings and team experience
- Concerns: Long-term support and vendor viability
- Resolution: Google Cloud to provide dedicated TAM and quarterly business reviews. Contractually commit to 3-year term with clearly defined SLAs.

**Finance Director** - HSBC
- Feedback: Strongly supports cost efficiency, likes predictable pricing model
- Concerns: Need for clear budget tracking and cost controls
- Resolution: Implement budget alerts, monthly cost reviews, and committed use contracts to lock in pricing

**Security Officer** - HSBC
- Feedback: Security posture meets requirements after POC validation
- Concerns: Data residency and compliance
- Resolution: All data constrained to asia-east2 region, compliance certifications verified

**Technical Lead** - Prive
- Feedback: Strongly supports GCP based on team experience and technical fit
- Concerns: Stakeholder perception of GCP's market position
- Resolution: Provide education on GCP's strengths and growth trajectory, focus on specific technical benefits

### Open Questions

None - all questions resolved during decision process.

---

## Review and Approval

| Role | Name | Status | Date | Comments |
|------|------|--------|------|----------|
| CTO | David Chen | Approved | 2025-09-20 | Approved with commitment to TAM and quarterly reviews |
| Technical Lead | Sarah Kim | Approved | 2025-09-18 | Strong technical fit |
| IT Director | Michael Wong | Approved | 2025-09-20 | Conditional on training plan for HSBC IT team |
| Security Officer | James Liu | Approved | 2025-09-18 | Security requirements met |
| Finance Director | Linda Tan | Approved | 2025-09-19 | Cost savings compelling |

---

## Change History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 0.1 | 2025-09-15 | Architecture Team | Initial draft with three options |
| 0.2 | 2025-09-17 | Architecture Team | Added detailed cost analysis |
| 0.3 | 2025-09-19 | Architecture Team | Incorporated stakeholder feedback |
| 1.0 | 2025-09-20 | Architecture Team | Final version with all approvals |

---

## Appendix

### Technical Diagrams

```
High-Level GCP Architecture
===========================

                    Internet
                       │
                       v
            ┌──────────────────┐
            │  Cloud Load      │
            │  Balancer        │
            │  + Cloud Armor   │
            └────────┬─────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         v                       v
  ┌─────────────┐         ┌─────────────┐
  │  Cloud Run  │         │     GKE     │
  │ (Stateless) │         │  (Stateful) │
  └──────┬──────┘         └──────┬──────┘
         │                       │
         └───────────┬───────────┘
                     │
         ┌───────────┴───────────┐
         │                       │
         v                       v
  ┌─────────────┐         ┌─────────────┐
  │  CloudSQL   │         │    Cloud    │
  │ (PostgreSQL)│         │   Storage   │
  └─────────────┘         └─────────────┘

            VPN Tunnel
                 │
                 v
          ┌─────────────┐
          │    HSBC     │
          │   Network   │
          │  (OpenAM,   │
          │ Entra ID)   │
          └─────────────┘
```

### Cost Analysis

**Three-Year Total Cost of Ownership Comparison:**

| Service Category | GCP | Azure | AWS |
|------------------|-----|-------|-----|
| Compute | $120K | $160K | $150K |
| Storage | $150K | $210K | $190K |
| Networking | $80K | $110K | $110K |
| Other Services | $70K | $100K | $100K |
| **Total** | **$420K** | **$580K** | **$550K** |
| vs. Budget | -$80K (16% under) | +$80K (16% over) | +$50K (10% over) |

**Cost Assumptions:**
- Average 300 active users
- 50TB data storage (documents and database)
- 1M API requests per day
- Standard support tier

### Risk Assessment Matrix

| Risk | Probability | Impact | Mitigation |
|------|------------|--------|------------|
| GCP service outage | Low | High | Multi-zone deployment, automated failover |
| Unexpected cost overrun | Medium | Medium | Budget alerts, committed use discounts, monthly reviews |
| Vendor lock-in concerns | Medium | Medium | Containerization, standard APIs, documented migration path |
| Team knowledge gap | Low | Low | Team has GCP experience, training plan for HSBC IT |
| Compliance issues | Low | High | Pre-approved certifications, data residency controls |
| Integration challenges | Medium | Medium | POC validated integration, VPN tunnel to HSBC network |
