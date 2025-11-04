---
# Document Metadata
title: "User Personas: HSBC Life Insurance Team"
status: draft
version: 0.5
author: Jason Morrissey
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Winky (HSBC Life)
  - Marvis H Y Lau
  - Edgar Gehringer
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/user-personas-wpb.md

# Validation Status
validation:
  interviews_completed: false
  workshops_completed: false
  surveys_completed: false
  target_validation_date: 2025-11-30
  notes: "PLACEHOLDER DOCUMENT - Requires input from Winky and HSBC Life team. Personas to be developed based on Life-specific requirements and workflows."
---

# User Personas: HSBC Life Insurance Team

**Document Status:** ⚠️ **DRAFT - REQUIRES HSBC LIFE INPUT** ⚠️

**Purpose:** This document will define detailed user personas for the HSBC Life Insurance team who will use the Client Portal for managing insurance-linked investment mandates. Currently a placeholder pending stakeholder input.

**Required Input From:** Winky (HSBC Life Lead) and Life Insurance team members

---

## ⚠️ IMPORTANT NOTICE ⚠️

**This document is currently a PLACEHOLDER and requires completion by HSBC Life stakeholders.**

The HSBC Life Insurance business has unique requirements that differ from general Asset Management operations. These differences include:

1. **Insurance-Specific Mandate Structures**
   - Unit-linked insurance products
   - Guaranteed investment contracts
   - Participating fund management
   - Segregated account management

2. **Regulatory Requirements**
   - Insurance solvency regulations (C-ROSS, Solvency II equivalents)
   - Policyholder protection requirements
   - Investment restrictions specific to insurance funds
   - Actuarial reporting requirements

3. **Operational Workflows**
   - Premium allocation workflows
   - Policy benefit payment tracking
   - Asset-liability matching
   - Actuarial valuation support

4. **Stakeholder Differences**
   - Actuarial teams as key users
   - Product management roles
   - Policy administration integration needs
   - Different client types (policyholders vs. institutional)

---

## Placeholder Persona Summary

**To be developed with HSBC Life team input:**

### Potential Persona Categories

Based on typical insurance asset management structures, HSBC Life may require personas such as:

1. **Insurance Portfolio Manager**
   - Manages unit-linked and participating fund investments
   - Focuses on asset-liability matching and policyholder guarantees
   - Needs: ALM analytics, guarantee cost monitoring, fund switching workflows

2. **Actuarial Manager**
   - Responsible for actuarial valuations and regulatory reporting
   - Requires detailed asset data for liability modeling
   - Needs: Data exports for actuarial systems, guarantee tracking, assumption analysis

3. **Product Manager (Insurance)**
   - Oversees insurance product performance and design
   - Monitors fund performance for policyholder communications
   - Needs: Product-level dashboards, fund fact sheets, performance attribution

4. **Operations Specialist (Insurance)**
   - Manages premium allocation, fund switches, and policy servicing
   - Handles high-volume transaction processing
   - Needs: Transaction tracking, reconciliation tools, exception management

5. **Compliance Officer (Insurance)**
   - Ensures investment compliance with insurance regulations
   - Monitors solvency ratios and investment restrictions
   - Needs: Regulatory dashboards, investment limit monitoring, audit trails

---

## Questions for HSBC Life Team

### Business Context Questions

1. **What are the primary differences between HSBC Life's use of the portal vs. general AM operations?**
   - Expected Answer: [To be provided by Winky/Life team]

2. **What insurance-specific workflows must the portal support?**
   - Expected Answer: [To be provided by Winky/Life team]

3. **What are the unique regulatory requirements for Life Insurance mandates?**
   - Expected Answer: [To be provided by Winky/Life team]

4. **How many users from HSBC Life will use the portal, and in what roles?**
   - Expected Answer: [To be provided by Winky/Life team]

### Persona Definition Questions

5. **Who are the primary user types within HSBC Life who will use the portal?**
   - Expected Answer: [To be provided by Winky/Life team]

6. **What are the critical daily/weekly/monthly workflows for each user type?**
   - Expected Answer: [To be provided by Winky/Life team]

7. **What are the biggest pain points in current systems/processes?**
   - Expected Answer: [To be provided by Winky/Life team]

8. **What portal features are most critical for HSBC Life operations?**
   - Expected Answer: [To be provided by Winky/Life team]

### Integration Questions

9. **What insurance/actuarial systems need integration with the portal?**
   - Examples: Policy administration systems, actuarial modeling tools, etc.
   - Expected Answer: [To be provided by Winky/Life team]

10. **What data flows are unique to Life Insurance operations?**
    - Examples: Premium allocation, benefit payments, fund switches
    - Expected Answer: [To be provided by Winky/Life team]

### Success Criteria Questions

11. **How will success be measured for HSBC Life portal adoption?**
    - Expected Answer: [To be provided by Winky/Life team]

12. **What KPIs are most important for Life Insurance operations?**
    - Expected Answer: [To be provided by Winky/Life team]

---

## Development Roadmap

### Phase 1: Discovery (Week 1-2)
- [ ] Schedule kickoff meeting with Winky and Life Insurance team
- [ ] Identify key stakeholders and user representatives
- [ ] Distribute questionnaire to gather initial requirements
- [ ] Review existing Life Insurance processes and systems

### Phase 2: Research (Week 2-4)
- [ ] Conduct 8-12 user interviews with Life Insurance staff
- [ ] Shadow 3-5 users performing insurance-specific workflows
- [ ] Document current pain points and inefficiencies
- [ ] Map insurance-specific regulatory requirements

### Phase 3: Persona Development (Week 4-5)
- [ ] Draft personas based on interview findings
- [ ] Document insurance-specific user journeys
- [ ] Define feature priorities for Life Insurance users
- [ ] Create persona validation workshop materials

### Phase 4: Validation (Week 5-6)
- [ ] Present draft personas to Life Insurance team
- [ ] Conduct validation workshop with stakeholders
- [ ] Gather feedback and refine personas
- [ ] Obtain sign-off from Winky and Life leadership

### Phase 5: Integration (Week 6-7)
- [ ] Update client-portal-mvp.md with Life requirements
- [ ] Create Life-specific feature specifications
- [ ] Prioritize backlog items for Life Insurance needs
- [ ] Define acceptance criteria with Life team input

---

## Preliminary Feature Considerations

**Features likely important for Life Insurance (to be validated):**

### Insurance-Specific Features

1. **Unit-Linked Fund Management**
   - Real-time unit pricing and NAV calculations
   - Fund switch processing and reconciliation
   - Premium allocation tracking
   - Policyholder transaction history

2. **Asset-Liability Matching (ALM)**
   - Duration matching dashboards
   - Cash flow matching analytics
   - Guarantee cost monitoring
   - Solvency ratio tracking

3. **Actuarial Data Exports**
   - Detailed asset data for actuarial valuation systems
   - Historical performance for assumption setting
   - Risk factor exposures for ALM models
   - Scenario analysis data

4. **Regulatory Reporting (Insurance)**
   - Solvency monitoring dashboards
   - Investment limit compliance tracking
   - Regulatory template reports (C-ROSS, local regulations)
   - Audit trails for regulatory inspections

5. **Product Performance Monitoring**
   - Fund fact sheets for policyholder communication
   - Benchmark comparisons for unit-linked funds
   - Guarantee trigger monitoring
   - Product profitability analytics

### Standard AM Features (with Life Insurance adaptations)

- **KPI Dashboards** - Adapted for insurance metrics (solvency, guarantees, ALM ratios)
- **Client Reporting** - Modified for policyholder communications vs. institutional clients
- **Document Management** - Insurance contracts, product disclosures, regulatory filings
- **Mandate Onboarding** - New insurance product launch workflows

---

## Integration Considerations

**Potential insurance-specific integrations (to be confirmed):**

### Policy Administration Systems
- Premium processing systems
- Policy servicing platforms
- Benefit payment systems
- Fund switch processing

### Actuarial Systems
- Actuarial valuation software
- ALM modeling tools
- Assumption management systems
- Regulatory reporting platforms

### Insurance-Specific Data Sources
- Unit pricing systems
- Guarantee calculation engines
- Solvency monitoring tools
- Policyholder databases

---

## Risk Flags for HSBC Life Requirements

⚠️ **Risks if Life requirements not properly captured:**

1. **Scope Gaps** - Portal may not support critical insurance workflows
2. **Integration Failures** - Missing connections to essential insurance systems
3. **Regulatory Non-Compliance** - Portal may not meet insurance regulatory requirements
4. **User Adoption Issues** - Life team cannot use portal for daily operations
5. **Duplicate Systems** - Life team forced to maintain parallel systems

⚠️ **Mitigation:** Immediate engagement with Winky and Life team to define requirements

---

## Immediate Actions Required

### Week 1 Actions (Priority: URGENT)

1. **Schedule Discovery Meeting**
   - **Owner:** Marvis Lau / Project Manager
   - **Participants:** Winky, Life team leads, project team
   - **Objective:** Kickoff Life persona development process
   - **Deliverable:** Agreed timeline and participant list

2. **Distribute Requirements Questionnaire**
   - **Owner:** Business Analyst
   - **Participants:** Life Insurance users
   - **Objective:** Gather initial requirements and pain points
   - **Deliverable:** Completed questionnaire responses

3. **Review Existing Life Documentation**
   - **Owner:** Project Team
   - **Documents:** Current process maps, system diagrams, regulatory requirements
   - **Objective:** Understand Life business context
   - **Deliverable:** Summary of Life-specific requirements

### Month 1 Actions

4. **Conduct User Interviews**
   - **Target:** 8-12 Life Insurance staff across different roles
   - **Format:** 1-hour structured interviews
   - **Objective:** Deep dive into workflows and pain points
   - **Deliverable:** Interview notes and insights

5. **Develop Draft Personas**
   - **Based on:** Interview findings and workflow observations
   - **Include:** Backgrounds, goals, needs, pain points, quotes
   - **Deliverable:** Draft persona documents for validation

6. **Validation Workshop**
   - **Participants:** Winky, Life team representatives
   - **Format:** 2-hour interactive workshop
   - **Objective:** Validate and refine personas
   - **Deliverable:** Stakeholder-approved personas

---

## Contact Information

**Primary Stakeholder:**
- **Name:** Winky
- **Role:** HSBC Life Insurance Lead
- **Contact:** [To be added]

**Project Contacts:**
- **Programme Manager:** Marvis H Y Lau
- **Initiative Lead:** Jason Morrissey
- **Lead Architect:** Wilson C W TAI

**For Questions or Input:**
Please contact Marvis Lau or Jason Morrissey to provide HSBC Life requirements and participate in persona development workshops.

---

## Appendix: Insurance Asset Management Context

### Background on Insurance Investment Management

Insurance companies manage assets to back policyholder liabilities, creating unique requirements:

**Key Characteristics:**
- **Long-term horizon** - Insurance liabilities often span decades
- **Regulatory constraints** - Strict investment limits and solvency requirements
- **Liability-driven** - Investments must match liability cashflows and duration
- **Guarantees** - Many products include minimum return guarantees
- **Policyholder focus** - Ultimate clients are individual policyholders, not institutions

**Common Insurance Product Types:**
1. **Unit-Linked** - Policyholders bear investment risk, funds track market performance
2. **Participating** - Policyholders share in investment returns via bonuses
3. **Guaranteed** - Fixed or minimum guaranteed returns
4. **Segregated Accounts** - Institutional insurance clients with dedicated mandates

**Typical Regulatory Requirements:**
- Minimum solvency capital requirements
- Investment concentration limits
- Asset-liability matching requirements
- Policyholder protection rules
- Actuarial valuation standards

---

## Document Status

**Current Status:** DRAFT - Awaiting HSBC Life Input

**Next Review:** Upon receipt of input from Winky and Life Insurance team

**Expected Completion:** End of Month 1 (following user research)

**Blocking Issues:**
- Winky and Life team availability for interviews
- Access to insurance-specific process documentation
- Identification of representative users for interviews

---

**END OF PLACEHOLDER DOCUMENT**

**This document will be substantially revised once HSBC Life stakeholder input is received.**
