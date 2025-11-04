---
# Document Metadata
title: "Functional Requirement: Seismic CMS Integration"
status: draft
version: 1.0
author: Project Team
created: 2025-10-23
last_updated: 2025-10-23
reviewers:
  - Wilson C W TAI (Lead Solution Architect)
  - Jason Morrissey (Initiative Lead)
  - HSBC Marketing Team
  - HSBC Compliance Team
related_docs:
  - requirements/business-requirements/client-portal-mvp.md
  - requirements/business-requirements/user-personas-am.md
  - requirements/business-requirements/GAP-ANALYSIS.md
  - requirements/functional-requirements/integration-clearwater.md
  - requirements/functional-requirements/integration-appian.md

# Integration Metadata
integration:
  system_name: "Seismic CMS"
  vendor: "Seismic Software Inc."
  purpose: "Sales and marketing content management"
  criticality: "Medium - MVP Important"
  integration_type: "Bidirectional API"
  data_flow: "Bidirectional (Portal ↔ Seismic)"
  mvp_priority: "Important"
---

# Functional Requirement: Seismic CMS Integration

## Executive Summary

### Purpose
This document defines the functional requirements for integrating Seismic CMS (Content Management System) with the HSBC Asset Management Client Portal. Seismic manages sales and marketing collateral including fund fact sheets, investment outlooks, performance reports, pitch decks, and compliance-approved documents. Integration enables portal users to access approved content directly through the portal interface without navigating to a separate Seismic system.

### Integration Overview

**System:** Seismic CMS (Content Management and Sales Enablement Platform)
**Primary Function:** Document library and content distribution
**Integration Type:** Bidirectional API (Portal reads from Seismic, writes document access logs back)
**MVP Criticality:** Medium - Important for client-facing documentation
**Expected MVP Delivery:** Q4 2025

**Key Capabilities Exposed:**
- Document library with search and filtering
- Content categorization (by asset class, product, document type)
- Version control and approval workflow tracking
- Document preview and download
- Content expiration and compliance tracking
- Usage analytics (views, downloads, shares)

### Integration Architecture Decision

After evaluating three integration approaches, this document recommends a **Custom UI with Bidirectional API** approach for MVP, with potential enhancement to hybrid iframe embedding for specific use cases post-MVP.

---

## Business Context

### Current State (Pre-Portal)

**How document management works today:**

1. **Fragmented Document Access**
   - Marketing materials stored in Seismic
   - Client reports generated in separate systems (Clearwater, internal tools)
   - No unified document library accessible to all stakeholders
   - Client Relations must search multiple systems to find materials

2. **Separate Login Required**
   - Client Relations staff must log into Seismic separately
   - Not all staff have Seismic licenses (expensive)
   - Mobile access to Seismic limited
   - Clients cannot access document library directly

3. **Manual Document Sharing**
   - Client Relations downloads documents from Seismic
   - Documents emailed to clients as attachments
   - No tracking of what documents were shared with which clients
   - Risk of sharing outdated or non-compliant versions

4. **Limited Search and Discovery**
   - Seismic search requires knowing exact document names or tags
   - No client-specific document recommendations
   - Difficult to find latest versions when multiple versions exist
   - No integration with client context (e.g., "show me documents for equities clients")

5. **Compliance Challenges**
   - No automatic alerts when documents expire or are withdrawn
   - Client Relations may inadvertently share outdated materials
   - Difficult to audit which documents were shared with which clients
   - No enforcement of "internal only" vs "client-facing" document restrictions

### Pain Points

**For Client Relations Managers:**
- Must log into separate Seismic system to find documents
- Time-consuming search for relevant documents during client meetings
- Risk of sharing outdated or non-compliant documents
- Cannot quickly access document library on mobile
- Manual process to email documents to clients

**For Clients (Institutional Investors):**
- No self-service access to HSBC AM marketing materials
- Must request documents via email and wait for response
- Cannot browse full catalog of available materials
- No visibility into latest research or investment outlooks
- Miss important updates or new fund launches

**For Marketing Team:**
- Cannot track which documents are most used by Client Relations
- No visibility into client engagement with materials (views, downloads)
- Difficult to identify content gaps or outdated materials
- Cannot push important updates to Client Relations proactively

**For Compliance Team:**
- Cannot enforce document expiration policies across all channels
- Risk of non-compliant materials being shared externally
- Difficult to audit document sharing for regulatory inspections
- No automated workflow to withdraw outdated materials

### Desired Future State (With Portal Integration)

**Unified Document Library:**
- Portal displays Seismic document library with intuitive search
- Documents categorized by asset class, product, region, document type
- Smart search with autocomplete and filters
- Document preview (inline PDF viewer) without download
- Mobile-optimized browsing and search

**Self-Service Client Access:**
- Clients can browse marketing materials directly in portal
- Content recommendations based on client's mandate profile
- Alert notifications when new relevant content published
- Personalized document library for each client

**Intelligent Content Recommendations:**
- Portal suggests relevant documents based on client context
  - Client meeting → Recommend pitch deck and recent performance report
  - Equity client → Show equity fund fact sheets and outlooks
  - New client → Display onboarding materials and firm overview
- Machine learning recommendations based on usage patterns

**Compliance Enforcement:**
- Portal only displays compliance-approved documents
- Automatic removal of expired or withdrawn documents
- "Internal Only" documents hidden from client view
- Audit trail of all document views, downloads, and shares

**Usage Analytics:**
- Marketing team can track document engagement metrics
- Identify most popular documents and content gaps
- Client Relations managers see which documents their clients viewed
- Insights for content strategy and updates

---

## Integration Architecture Decision

### Options Evaluated

#### Option 1: Embed Seismic Native UI (Iframe)

**Approach:**
- Embed Seismic document library interface directly in portal via iframe
- SSO integration for seamless authentication
- Native Seismic search and browse experience

**Pros:**
- ✅ Fast implementation (2-3 weeks)
- ✅ Zero custom UI development required
- ✅ Full Seismic feature set available (advanced search, collections, etc.)
- ✅ Seismic maintains and updates UI automatically
- ✅ No data synchronization challenges

**Cons:**
- ❌ Inconsistent user experience (Seismic UI != Portal UI)
- ❌ Requires Seismic licenses for all portal users (expensive)
- ❌ Cannot selectively show/hide documents based on portal context (client permissions, mandate type)
- ❌ Limited customization for AM-specific workflows
- ❌ Cannot integrate Seismic documents with other portal features (e.g., client dashboards)
- ❌ Mobile responsiveness depends on Seismic native UI
- ❌ Iframe may have performance issues (nested scrolling, slow load times)

**Technical Feasibility:** High
**Implementation Effort:** Low (2-3 weeks)
**Licensing Cost:** High (per-user Seismic licenses for all portal users)

---

#### Option 2: Custom UI with Seismic API (Full Custom)

**Approach:**
- Build custom document library UI in portal
- Use Seismic REST APIs to retrieve document metadata and content
- Use Seismic webhooks for content update notifications
- Complete custom UX aligned with portal design

**Pros:**
- ✅ Fully customized UX matching portal design language
- ✅ Selective document exposure based on user role and client context
- ✅ Integrated with portal workflows (e.g., attach documents to client meetings)
- ✅ Mobile-optimized custom responsive design
- ✅ Lower ongoing licensing costs (API access + limited Seismic licenses for content managers only)
- ✅ Can combine Seismic documents with documents from other sources (Clearwater reports, Appian workflows)
- ✅ Advanced features: Smart recommendations, client-specific document collections, usage analytics

**Cons:**
- ❌ Higher initial development effort (2-3 months)
- ❌ Requires Seismic API access and comprehensive documentation
- ❌ Must maintain custom code for UI changes
- ❌ Need to handle API rate limits and errors
- ❌ Complex webhook infrastructure required for real-time updates
- ❌ Document preview requires custom PDF viewer or third-party library

**Technical Feasibility:** Medium (depends on Seismic API availability and capabilities)
**Implementation Effort:** Medium-High (2-3 months)
**Licensing Cost:** Lower (API access + limited user licenses for content managers)

---

#### Option 3: Hybrid API + Iframe (Selective Embedding)

**Approach:**
- **Primary:** Custom document search and browse UI using Seismic API
- **Secondary:** Embed Seismic UI for advanced content management workflows (content managers only)
- **Document Display:** Custom preview with download via API

**Implementation Details:**

**Phase 1 - MVP (Q4 2025):**
1. **Custom Search & Browse**
   - Portal displays document library with custom UI
   - Search bar with autocomplete and filters
   - Document cards with thumbnail, title, description, tags
   - Filter by: Asset Class, Document Type, Date, Approval Status
   - Sort by: Relevance, Date, Popularity (downloads)

2. **Document Preview & Download**
   - Click document card opens inline PDF preview
   - Download button retrieves document from Seismic API
   - Share button sends document link via email
   - Document metadata displayed: Version, Approval Date, Expiry Date

3. **Content Recommendations**
   - Portal recommends documents based on client mandate profile
   - "Related Documents" section on client detail page
   - Alert notifications when new relevant content published

4. **Compliance Enforcement**
   - Portal filters documents based on approval status (only show approved)
   - Expired documents automatically hidden
   - "Internal Only" documents hidden from client view
   - Audit log tracks all document views and downloads

5. **Basic Analytics**
   - Marketing team can view document popularity metrics
   - Client Relations can see which documents their clients viewed
   - Export usage data to Excel

**Phase 2 - Post-MVP (H1 2026):**
6. **Advanced Search**
   - Natural language search ("equity funds in Asia")
   - Full-text search within document content (OCR for scanned PDFs)
   - Saved searches and favorites

7. **Personalized Collections**
   - Client Relations can create custom document collections for specific clients
   - "My Library" feature for saving frequently used documents
   - Share collections via secure link

8. **Content Management Iframe (Power Users)**
   - Marketing team can access full Seismic UI for content uploading, editing, approval workflows
   - Embed Seismic content management interface in portal admin section
   - Maintains advanced features for power users while providing simplified UI for most users

**Pros:**
- ✅ Balanced approach - custom UX for most users, native UI for power users
- ✅ Lower licensing costs (most users access via API, only content managers need full Seismic licenses)
- ✅ Can selectively expose features based on user role
- ✅ Fast MVP delivery (custom browse/preview), enhanced later (advanced features)
- ✅ Better mobile experience with custom responsive UI
- ✅ Integration with portal context (client profiles, mandate data)

**Cons:**
- ⚠️ Moderate development effort for MVP (1.5-2 months)
- ⚠️ Requires comprehensive Seismic API documentation
- ⚠️ Dual maintenance (custom UI + iframe for power users)

**Technical Feasibility:** Medium-High (depends on Seismic API capabilities)
**Implementation Effort:** Medium (1.5-2 months for MVP)
**Licensing Cost:** Medium (API access + limited licenses for content managers)

---

### Selected Approach: Custom UI with Bidirectional API (Option 2)

**Recommendation:** Implement Option 2 (Custom UI with Seismic API) for MVP

**Rationale:**

1. **User Experience Priority**
   - Majority of portal users (Client Relations, Clients, Portfolio Managers) need simplified document browsing
   - Custom UI provides intuitive search and discovery
   - Embedding Seismic UI creates inconsistent experience and requires extensive training

2. **Cost Optimization**
   - Seismic licenses are expensive (estimated $100-150/user/month)
   - Portal will have 50-100 users in MVP phase
   - Full Seismic licensing would cost $60K-180K annually
   - API + limited licenses (5-10 content managers) reduces cost to $10K-20K annually
   - ROI: Cost savings pay for custom development effort within 6-12 months

3. **Client Self-Service Enablement**
   - Clients cannot have Seismic licenses (external users)
   - Custom API integration allows client access to marketing materials
   - Self-service reduces Client Relations workload

4. **Contextual Intelligence**
   - API integration allows combining Seismic documents with client context
   - Smart recommendations: "Show documents relevant to this client's equity mandate"
   - Cannot achieve this with iframe embedding

5. **Compliance Control**
   - Portal can enforce stricter document visibility rules than Seismic native UI
   - Example: Hide "Internal Only" documents from clients, even if accidentally tagged incorrectly in Seismic
   - Audit trail tracks document access for regulatory compliance

6. **Mobile Optimization**
   - Custom responsive UI optimized for mobile (Client Relations on-the-go)
   - Seismic native UI may not be fully mobile-optimized

**MVP Scope (Q4 2025):**
- Custom document library with search, filters, and sorting
- Document preview (inline PDF viewer)
- Download and share functionality
- Content recommendations based on client mandate profile
- Compliance filtering (approval status, expiration, internal-only)
- Basic usage analytics dashboard
- Real-time webhook updates when documents published/updated/expired

**Post-MVP Enhancements (H1 2026):**
- Advanced search (natural language, full-text)
- Personalized document collections
- Iframe embedding for content management (power users only)
- Machine learning recommendations
- Integration with Appian workflows (attach Seismic documents to mandate onboarding)

**Deferred to Phase 3:**
- Content authoring and approval workflows in portal (keep in Seismic)
- Advanced analytics (engagement heatmaps, A/B testing)
- Document versioning and comparison tools

---

## Use Cases

### Use Case 1: Search and Browse Document Library

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** Find relevant marketing materials to share with client during preparation for upcoming meeting
**Frequency:** Multiple times weekly
**Priority:** High

**Preconditions:**
- Michelle is authenticated in portal
- Michelle has permission to access internal and client-facing documents
- Seismic integration is operational

**Main Flow:**

1. **Navigate to Document Library**
   - Michelle navigates to Portal → "Resources" → "Document Library"
   - Portal displays document library homepage

2. **View Document Library Homepage**
   - Portal displays search bar with placeholder: "Search fund fact sheets, reports, outlooks..."
   - Portal displays category filter buttons:
     - Asset Class: All | Equities | Fixed Income | Alternatives | Multi-Asset
     - Document Type: All | Fact Sheets | Performance Reports | Outlooks | Pitch Decks | Research
     - Region: All | Global | APAC | EMEA | Americas
     - Date: All | Last 30 Days | Last 90 Days | Last Year
   - Portal displays "Recommended for You" section with 6 document cards based on Michelle's typical client profile (equities focus)
   - Portal displays "Recently Viewed" section with Michelle's last 10 accessed documents
   - Portal displays "Most Popular This Month" section with 6 most downloaded documents by all users

3. **Filter by Asset Class**
   - Michelle clicks "Equities" filter button
   - Portal updates display to show only equity-related documents
   - Portal displays count: "142 documents found"

4. **Refine with Document Type Filter**
   - Michelle clicks "Fact Sheets" document type filter
   - Portal updates display to show only equity fund fact sheets
   - Portal displays count: "28 documents found"

5. **Sort by Date**
   - Michelle clicks "Sort by: Date (Newest First)" dropdown
   - Portal re-orders documents to show most recently published first

6. **Browse Document Cards**
   - Portal displays document cards in grid layout (3 columns on desktop, 1 column on mobile)
   - Each document card shows:
     - **Thumbnail** (PDF first page preview)
     - **Title:** "HSBC APAC Equity Fund - Q3 2025 Fact Sheet"
     - **Document Type Badge:** "Fact Sheet"
     - **Date:** "Published: October 1, 2025"
     - **Tags:** "Equities | APAC | Quarterly | Approved"
     - **Quick Actions:** 👁 Preview | ⬇ Download | 🔗 Share

7. **Preview Document**
   - Michelle clicks "👁 Preview" button on "HSBC APAC Equity Fund - Q3 2025 Fact Sheet"
   - Portal opens modal with inline PDF viewer
   - Document loads within 2 seconds
   - PDF viewer shows:
     - Page navigation (Page 1 of 4)
     - Zoom controls (Fit to Width | 100% | Zoom In | Zoom Out)
     - Download button
     - Print button
     - Close button (X)
   - Michelle reviews document content

8. **Download Document**
   - Michelle clicks "Download" button in PDF preview modal
   - Portal calls Seismic API: `GET /documents/{documentId}/content`
   - Seismic returns PDF binary content
   - Browser downloads file: "HSBC_APAC_Equity_Fund_Q3_2025_Fact_Sheet.pdf"
   - Portal logs download event to audit trail (user, document, timestamp)

9. **Close Preview and Continue Browsing**
   - Michelle clicks "X" to close PDF preview modal
   - Portal returns to document library grid view
   - Michelle can continue browsing other documents

10. **Share Document with Client (Later)**
    - Michelle clicks "🔗 Share" button on fact sheet card
    - Portal displays share modal with options:
      - **Copy Link:** Generates secure link to document (expires in 30 days)
      - **Email to Client:** Pre-fills email with document attachment/link
      - **Add to Collection:** Adds document to a custom collection for this client
    - Michelle selects "Email to Client"
    - Portal opens email composition modal with:
      - **To:** john.smith@client.com (auto-populated from client context)
      - **Subject:** "HSBC APAC Equity Fund - Q3 2025 Fact Sheet"
      - **Body:** Pre-filled professional message with document link
      - **Attachment:** Option to attach PDF directly or send secure link
    - Michelle clicks "Send Email"
    - Portal sends email via SMTP
    - Portal logs share event to audit trail

**Alternative Flows:**

**Alt 1: Text Search**
- Instead of using filters, Michelle types "APAC equity performance" in search bar
- Portal calls Seismic API: `GET /search?query=APAC+equity+performance`
- Seismic returns matching documents ranked by relevance
- Portal displays results with search term highlighting
- Portal shows "Did you mean?" suggestions if no exact matches

**Alt 2: Recent Documents Quick Access**
- Michelle clicks on document in "Recently Viewed" section
- Portal opens PDF preview modal directly (skip browse step)
- Faster access to frequently used documents

**Alt 3: Mobile Browsing**
- Michelle accesses portal on mobile phone
- Portal responsive design adapts to mobile screen:
  - Single-column card layout
  - Simplified filters (collapsible accordion)
  - Touch-optimized PDF viewer with swipe gestures
- Michelle can search, preview, and download on mobile

**Alt 4: Save to Favorites**
- Michelle frequently uses "HSBC APAC Equity Fund" fact sheet
- Michelle clicks "⭐ Add to Favorites" button (star icon)
- Portal saves document to Michelle's favorites list
- Michelle can access favorites via "My Library" tab (quick access)

**Alt 5: Filter by Expiration Status**
- Michelle wants to ensure she's only viewing current documents
- Michelle clicks "Show only: Active" filter (hides expired documents)
- Portal displays only documents with expiry date > today
- Prevents accidental sharing of outdated materials

**Exception Flows:**

**Error 1: Seismic API Unavailable**
- Michelle searches for documents
- Portal attempts to call Seismic API
- API request times out after 5 seconds
- Portal displays error: "⚠️ Document library temporarily unavailable. Please try again in a few minutes."
- Portal offers fallback: "View Cached Documents (Last Updated: Oct 22 09:00)"
- Portal displays cached document list (stale data, but still useful)

**Error 2: Document Not Found**
- Michelle clicks on document from "Recently Viewed"
- Seismic API returns 404 Not Found (document was deleted or archived)
- Portal displays error: "❌ This document is no longer available. It may have been removed or replaced."
- Portal suggests: "Browse similar documents" (shows related documents by tag)

**Error 3: Document Preview Fails**
- Michelle clicks "Preview" on a document
- PDF viewer fails to load (corrupt file or unsupported format)
- Portal displays error: "❌ Unable to preview this document."
- Portal offers "Download" button as fallback
- Michelle downloads and opens in Adobe Reader

**Error 4: Download Fails (File Too Large)**
- Michelle clicks "Download" on a large pitch deck (50MB)
- Download times out due to network constraints
- Portal displays error: "❌ Download failed. File size: 50MB. Please try on a faster connection or use desktop."
- Portal offers "Request via Email" option (portal emails document link to Michelle)

**Error 5: Search Returns No Results**
- Michelle searches for "cryptocurrency fund"
- Seismic API returns zero results
- Portal displays: "No documents found for 'cryptocurrency fund'"
- Portal suggests:
  - "Try different keywords"
  - "Browse All Documents"
  - "Contact marketing@hsbc.com to request materials"

**Error 6: Expired Document Attempted Share**
- Michelle attempts to share a document that expired yesterday
- Portal validation detects expiry date < today
- Portal displays warning: "⚠️ This document has expired and cannot be shared with clients."
- Portal suggests: "Contact Marketing team for updated version."
- Portal prevents email sending (compliance safeguard)

**Postconditions:**
- Michelle found relevant marketing materials for client meeting
- Document access logged in audit trail (user, document, timestamp, action: view/download/share)
- Document usage data synced back to Seismic for analytics
- Client receives professional email with document link/attachment

**Success Criteria:**
- Michelle can find relevant documents within 1 minute
- Search returns accurate results with <2 second response time
- Document preview loads within 3 seconds
- Download completes within 5 seconds for typical documents (<10MB)
- Mobile experience allows full functionality (search, preview, download)

**Acceptance Criteria:**
- [ ] Document library displays with category filters (Asset Class, Document Type, Region, Date)
- [ ] Search bar supports text queries with autocomplete suggestions
- [ ] Document cards show thumbnail, title, type, date, tags, and quick actions
- [ ] "Preview" button opens inline PDF viewer in modal
- [ ] "Download" button triggers file download and logs event
- [ ] "Share" button opens share modal with email and link options
- [ ] "Add to Favorites" saves document to user's favorites list
- [ ] "Recently Viewed" section shows last 10 accessed documents
- [ ] "Recommended for You" section displays personalized suggestions
- [ ] Filters update document count dynamically ("142 documents found")
- [ ] Sort options work correctly (Date, Relevance, Popularity)
- [ ] Mobile responsive design adapts layout to small screens
- [ ] Expired documents are hidden from search results (unless explicitly toggled on)
- [ ] Error messages are user-friendly and suggest corrective actions
- [ ] Audit trail logs all document views, downloads, and shares

---

### Use Case 2: Client Self-Service Document Access

**Actor:** John Smith (Client - ABC Corporation)
**Goal:** Browse HSBC AM marketing materials and download fund fact sheets without contacting Client Relations
**Frequency:** Weekly (proactive research)
**Priority:** Medium

**Preconditions:**
- John (client user) is authenticated in portal with "Client" role
- John has permission to access "Client-Facing" documents only (not "Internal Only")
- John's client profile indicates equity mandate focus
- Seismic integration is operational

**Main Flow:**

1. **Access Client Portal**
   - John logs into HSBC Asset Management Client Portal
   - Portal displays client dashboard with navigation menu

2. **Navigate to Document Library**
   - John clicks "Resources" menu item
   - Portal displays "Document Library" tab
   - Portal shows client-friendly welcome message:
     - "Welcome to HSBC Asset Management's resource library. Browse our latest fund fact sheets, investment outlooks, and market insights."

3. **View Curated Document Collections**
   - Portal displays curated collections (pre-filtered for John based on his mandate profile):
     - **"Your Funds"** - Documents related to John's active mandates (APAC Equity Fund, Global Fixed Income Fund)
     - **"Latest Updates"** - Recently published documents relevant to John's interests (equities)
     - **"Investment Outlooks"** - Quarterly and monthly market commentary
     - **"ESG Resources"** - ESG reports and sustainability materials (if client has ESG mandate)

4. **Browse "Your Funds" Collection**
   - John clicks on "Your Funds" collection
   - Portal displays documents specific to John's active mandates:
     - HSBC APAC Equity Fund - Q3 2025 Fact Sheet (Published Oct 1)
     - HSBC APAC Equity Fund - September 2025 Performance Report (Published Oct 5)
     - HSBC Global Fixed Income Fund - Q3 2025 Fact Sheet (Published Oct 1)
     - HSBC Global Fixed Income Fund - September 2025 Performance Report (Published Oct 5)
   - Portal displays count: "4 documents in this collection"

5. **Preview Fund Fact Sheet**
   - John clicks "Preview" on "HSBC APAC Equity Fund - Q3 2025 Fact Sheet"
   - Portal opens PDF preview modal
   - John reviews fund performance, holdings, and strategy
   - PDF viewer allows zooming and page navigation

6. **Download for Internal Distribution**
   - John clicks "Download" button
   - Portal logs download event (client user, document, timestamp)
   - Browser downloads PDF: "HSBC_APAC_Equity_Fund_Q3_2025_Fact_Sheet.pdf"
   - John saves document to share with internal investment committee

7. **Search for Specific Topic**
   - John wants to understand HSBC's ESG approach
   - John types "ESG sustainability" in search bar
   - Portal calls Seismic API with query + client permission filter (exclude "Internal Only" docs)
   - Portal displays search results:
     - HSBC Asset Management ESG Policy (Published 2025-Q2)
     - HSBC Sustainable Equity Fund Fact Sheet (Published 2025-Q3)
     - ESG Integration in Fixed Income - White Paper (Published 2025-Q1)
   - Portal shows count: "3 documents found"

8. **Subscribe to Updates**
   - John wants to receive alerts when new equity-related documents are published
   - John clicks "🔔 Subscribe to Updates" button
   - Portal displays subscription preferences modal:
     - **Document Categories:** [x] Fund Fact Sheets, [x] Investment Outlooks, [ ] Research Reports, [ ] Firm News
     - **Asset Classes:** [x] Equities, [x] Multi-Asset, [ ] Fixed Income, [ ] Alternatives
     - **Notification Frequency:** [ ] Immediately, [x] Daily Digest, [ ] Weekly Summary
   - John saves preferences
   - Portal stores subscription settings

9. **Receive Email Alert (Later)**
   - HSBC Marketing publishes new "Q4 2025 Equity Outlook" document in Seismic
   - Seismic sends webhook to portal: "Document published"
   - Portal receives webhook, identifies document matches John's subscription preferences
   - Portal sends email notification to John:
     ```
     To: john.smith@client.com
     Subject: [HSBC AM] New Document Published - Q4 2025 Equity Outlook

     Hello John,

     A new document has been published that may be of interest to you:

     📄 Q4 2025 Equity Outlook
     Published: October 20, 2025
     Category: Investment Outlook | Equities

     Summary: Our outlook for global equity markets in Q4 2025, covering key themes, sector views, and positioning.

     View in Portal: https://portal.hsbc.com/documents/Q4_2025_Equity_Outlook
     Direct Download: https://portal.hsbc.com/api/documents/12345/download

     You are receiving this email because you subscribed to updates for Equities and Investment Outlooks.
     Manage preferences: https://portal.hsbc.com/settings/notifications
     ```

10. **Provide Feedback (Optional)**
    - John reads document and finds it valuable
    - John clicks "👍 Helpful" button at bottom of document preview
    - Portal logs feedback event
    - Marketing team can track document usefulness

**Alternative Flows:**

**Alt 1: Browse All Available Documents**
- Instead of curated collections, John clicks "Browse All Documents"
- Portal displays full document library (filtered to show only client-facing documents)
- John can use filters and search like Use Case 1
- Internal-only documents are automatically excluded (no "Internal Only" badge visible to John)

**Alt 2: Request Document Not Available**
- John searches for specific document that's not available in portal
- Portal displays "No results found"
- Portal shows "Request Document" button
- John clicks button, portal displays request form:
  - Document Description: [Text area]
  - Reason for Request: [Text area]
- John submits request
- Portal sends email to Michelle Lee (John's Client Relations Manager):
  - "Your client John Smith requested a document: [Description]"
- Michelle can respond with document or explanation

**Alt 3: Share Document with Colleague**
- John wants to share fact sheet with colleague at ABC Corporation
- John clicks "🔗 Share" button
- Portal generates secure share link: `https://portal.hsbc.com/shared/abc123` (expires 30 days)
- John copies link and emails to colleague
- Colleague clicks link, can view document without portal login (if share link is configured for public access)
- Portal logs share event

**Exception Flows:**

**Error 1: Unauthorized Document Access Attempt**
- John discovers URL for "Internal Only" document via web search
- John navigates to: `https://portal.hsbc.com/documents/internal-strategy-deck`
- Portal checks document permissions
- Portal detects document is marked "Internal Only" and John is "Client" role
- Portal displays: "❌ Access Denied - This document is for internal use only."
- Portal logs unauthorized access attempt to security audit log
- Portal sends alert to IT Security if repeated attempts detected

**Error 2: Expired Link**
- John receives email with document link from 60 days ago
- John clicks link
- Portal detects document has expired or link has exceeded 30-day expiry
- Portal displays: "⚠️ This document is no longer available. It may have been updated or expired."
- Portal suggests: "Visit Document Library to find the latest version"

**Error 3: Download Quota Exceeded (Potential Future Feature)**
- If portal implements download quotas for clients (e.g., 50 downloads/month)
- John attempts 51st download in month
- Portal displays: "⚠️ Monthly download limit reached (50/50). Limit resets on [Date]."
- Portal suggests: "Contact your Client Relations Manager for additional access."

**Postconditions:**
- John successfully accessed marketing materials without contacting Client Relations
- Michelle Lee's workload reduced (no manual document sharing needed)
- Document access logged for compliance audit
- John subscribed to updates and will receive proactive notifications
- Marketing team gains visibility into client engagement with materials

**Success Criteria:**
- John can find relevant documents within 2 minutes (no prior training)
- Document preview loads within 3 seconds
- Download completes within 5 seconds
- Client-facing documents are clearly distinguished from internal documents (client never sees internal docs)
- Email notifications delivered within 1 hour of document publication

**Acceptance Criteria:**
- [ ] Client users (role: "Client") can access document library
- [ ] Curated collections displayed based on client's mandate profile ("Your Funds")
- [ ] Search and filters work correctly for client users
- [ ] "Internal Only" documents are automatically excluded from client view (no error messages, just hidden)
- [ ] Document preview and download work identically to Use Case 1
- [ ] "Subscribe to Updates" allows clients to configure notification preferences
- [ ] Email notifications sent when new documents matching client preferences are published
- [ ] "Request Document" form sends email to Client Relations Manager
- [ ] Secure share links allow sharing with colleagues (with configurable expiry)
- [ ] Unauthorized access attempts logged and alerted to security team
- [ ] Client interface is simplified compared to internal user interface (no admin features visible)

---

### Use Case 3: Receive Real-Time Document Update Notifications

**Actor:** System (Automated) + Michelle Lee (Notification Recipient)
**Goal:** Notify relevant users immediately when new documents are published or existing documents are updated/expired
**Frequency:** Continuous (webhook-driven)
**Priority:** High

**Preconditions:**
- Seismic webhook integration is configured and operational
- Portal webhook receiver endpoint is accessible: `https://portal.hsbc.com/api/webhooks/seismic`
- Webhook authentication is configured (API key or HMAC signature)
- Users have notification preferences set in portal

**Main Flow:**

1. **Document Published in Seismic**
   - Marketing team publishes new "Q4 2025 APAC Equity Outlook" document in Seismic
   - Marketing team completes approval workflow in Seismic
   - Seismic workflow engine marks document as "Approved for Distribution"
   - Seismic triggers webhook to portal

2. **Seismic Sends Webhook**
   - Seismic sends POST request to portal webhook endpoint:
     ```http
     POST https://portal.hsbc.com/api/webhooks/seismic
     Content-Type: application/json
     X-Seismic-Signature: sha256=def456...
     X-Seismic-Event-Type: document.published

     {
       "eventType": "document.published",
       "eventId": "evt_seismic_789",
       "timestamp": "2025-10-20T10:00:00Z",
       "documentId": "doc_12345",
       "documentName": "Q4 2025 APAC Equity Outlook",
       "documentType": "Investment Outlook",
       "fileFormat": "PDF",
       "fileSize": 2457600,
       "version": "1.0",
       "approvalStatus": "approved",
       "approvedBy": "Emily Zhang (Marketing Manager)",
       "approvedAt": "2025-10-20T09:55:00Z",
       "expiryDate": "2026-01-20",
       "visibility": "client-facing",
       "categories": ["Equities", "Investment Outlook", "APAC"],
       "tags": ["Q4", "2025", "Equity", "APAC", "Outlook", "Strategy"],
       "assetClasses": ["Equities"],
       "regions": ["APAC"],
       "description": "Our outlook for APAC equity markets in Q4 2025, covering key themes, sector views, and positioning recommendations.",
       "thumbnailUrl": "https://seismic.hsbc.com/api/documents/doc_12345/thumbnail",
       "downloadUrl": "https://seismic.hsbc.com/api/documents/doc_12345/content",
       "notifyUsers": [
         "michelle.lee@hsbc.com",
         "sarah.chen@hsbc.com"
       ],
       "notifyClients": true,
       "clientFilter": {
         "assetClasses": ["Equities"],
         "regions": ["APAC"]
       }
     }
     ```

3. **Portal Receives Webhook**
   - Portal webhook receiver validates signature (HMAC SHA-256)
   - Portal confirms webhook authenticity
   - Portal logs incoming webhook to audit trail
   - Portal responds with `200 OK` immediately (within 1 second)

4. **Portal Processes Webhook**
   - Portal extracts document metadata
   - Portal stores document metadata in local database (cache):
     - Document ID: `doc_12345`
     - Name: "Q4 2025 APAC Equity Outlook"
     - Type: Investment Outlook
     - Asset Classes: Equities
     - Regions: APAC
     - Visibility: Client-Facing
     - Expiry Date: 2026-01-20
     - Approval Status: Approved
     - Published Date: 2025-10-20T10:00:00Z
   - Portal updates document search index (Elasticsearch or similar)

5. **Portal Identifies Notification Recipients**
   - Portal queries user subscription preferences:
     - **Michelle Lee:** Subscribed to "Investment Outlooks" + "Equities" → Match
     - **Sarah Chen:** Subscribed to "All Updates" → Match
     - **Client: John Smith (ABC Corp):** Equity mandate + APAC region → Match
     - **Client: Jane Doe (XYZ Ltd):** Fixed Income mandate + Europe region → No Match
   - Portal identifies 3 recipients: Michelle, Sarah, John

6. **Portal Generates In-App Notifications**
   - Portal creates in-app notifications:
     - **Michelle:** "📄 New Investment Outlook: Q4 2025 APAC Equity Outlook"
     - **Sarah:** "📄 New Investment Outlook: Q4 2025 APAC Equity Outlook"
     - **John:** "📄 HSBC has published a new outlook for APAC equity markets"
   - Notifications appear in portal notification bell icon
   - Unread notification count increments

7. **Portal Sends Email Notifications**
   - Portal checks notification preferences:
     - Michelle: Email enabled (immediate notifications)
     - Sarah: Email enabled (daily digest)
     - John (client): Email enabled (immediate notifications)
   - Portal sends immediate emails to Michelle and John:
     ```
     To: michelle.lee@hsbc.com
     Subject: [HSBC AM] New Document Published - Q4 2025 APAC Equity Outlook

     Hello Michelle,

     A new Investment Outlook has been published:

     📄 Q4 2025 APAC Equity Outlook
     Published: October 20, 2025
     Category: Investment Outlook | Equities | APAC
     Expires: January 20, 2026

     Summary:
     Our outlook for APAC equity markets in Q4 2025, covering key themes, sector views, and positioning recommendations.

     This document may be relevant for your clients with APAC equity mandates.

     View in Portal: https://portal.hsbc.com/documents/doc_12345
     Direct Download: https://portal.hsbc.com/api/documents/doc_12345/download

     You are receiving this email because you subscribed to Investment Outlook updates.
     Manage preferences: https://portal.hsbc.com/settings/notifications
     ```

   - Portal queues Sarah's notification for daily digest (sent at 8am next day)

8. **Portal Updates Dashboard**
   - Portal updates "Latest Updates" section on homepage
   - Portal adds document card to top of document library
   - If Michelle or Sarah have portal open, page auto-refreshes via WebSocket
   - "Latest Updates" badge appears: "1 New Document"

9. **Michelle Receives Notification**
   - Michelle sees notification bell icon turn red (1 new notification)
   - Michelle clicks notification bell
   - Portal displays notification list:
     - **New:** "📄 New Investment Outlook: Q4 2025 APAC Equity Outlook" - 5 min ago
     - "Mandate onboarding advanced for XYZ Corp" - 1 hour ago
   - Michelle clicks on outlook notification
   - Portal navigates to document detail page

10. **Michelle Reviews and Shares with Clients**
    - Michelle previews document in portal
    - Michelle identifies 3 clients with APAC equity mandates who would benefit
    - Michelle uses "Share" button to email document to all 3 clients
    - Portal logs share events

**Alternative Flows:**

**Alt 1: Document Updated (New Version)**
- Webhook event type: `document.updated`
- Portal receives webhook with new version number (v1.1)
- Portal updates cached document metadata
- Portal sends notification: "📄 Updated: Q4 2025 APAC Equity Outlook (v1.1)"
- Email explains what changed: "This document has been updated to reflect recent market developments."

**Alt 2: Document Expired**
- Webhook event type: `document.expired`
- Portal receives webhook indicating document exceeded expiry date
- Portal updates document status to "Expired"
- Portal hides document from search results (unless "Show Expired" toggled on)
- Portal sends alert to Michelle: "⚠️ Document Expired: Q3 2025 APAC Equity Outlook"
- Email suggests: "This document is no longer available for client distribution. Check for updated version."

**Alt 3: Document Withdrawn (Compliance Issue)**
- Webhook event type: `document.withdrawn`
- Portal receives webhook indicating compliance issue discovered
- Portal immediately removes document from search results
- Portal displays "Withdrawn" badge on document detail page
- Portal sends urgent alert to all users who downloaded document:
   ```
   To: michelle.lee@hsbc.com
   Subject: [URGENT] Document Withdrawn - Q4 2025 APAC Equity Outlook

   IMPORTANT NOTICE:

   The following document has been withdrawn and should NOT be distributed to clients:

   📄 Q4 2025 APAC Equity Outlook

   Reason: Compliance review identified inaccurate performance data.

   If you have already shared this document with clients, please:
   1. Send corrective communication immediately
   2. Contact Compliance team (compliance@hsbc.com)

   A corrected version will be published shortly.
   ```
- Portal prevents further downloads/shares

**Alt 4: Daily Digest Email (Sarah's Preference)**
- Sarah has "Daily Digest" notification preference
- Portal queues all day's document notifications
- At 8:00 AM next day, portal sends consolidated email:
   ```
   To: sarah.chen@hsbc.com
   Subject: [HSBC AM] Daily Digest - 3 New Documents

   Good morning Sarah,

   Here are the documents published yesterday:

   1. 📄 Q4 2025 APAC Equity Outlook
      Category: Investment Outlook | Equities | APAC
      Published: Oct 20, 2025
      [View] [Download]

   2. 📄 HSBC Global Fixed Income Fund - September Performance Report
      Category: Performance Report | Fixed Income | Global
      Published: Oct 20, 2025
      [View] [Download]

   3. 📄 ESG Integration in Private Equity - White Paper
      Category: Research | Alternatives | ESG
      Published: Oct 20, 2025
      [View] [Download]

   View all documents: https://portal.hsbc.com/documents

   You are receiving this daily digest of document updates.
   Change to immediate notifications: https://portal.hsbc.com/settings/notifications
   ```

**Exception Flows:**

**Error 1: Invalid Webhook Signature**
- Portal receives webhook with incorrect signature
- Portal validation fails
- Portal responds with `401 Unauthorized`
- Portal logs security alert: "Webhook authentication failed from IP x.x.x.x"
- Portal sends alert to IT Security team
- Webhook NOT processed (prevent malicious events)

**Error 2: Duplicate Webhook (Idempotency)**
- Portal receives webhook for document publication
- Portal processes and creates notifications
- 5 minutes later, Seismic re-sends identical webhook (retry)
- Portal detects duplicate: `eventId` already processed
- Portal responds `200 OK` (acknowledge)
- Portal does NOT create duplicate notifications
- Portal logs: "Duplicate webhook ignored for event evt_seismic_789"

**Error 3: Document Already Exists**
- Portal receives "document.published" webhook for document already in cache
- Portal checks local database: Document ID `doc_12345` already exists
- Portal treats as update instead of new document
- Portal updates metadata (version, approval date)
- Portal sends "Document Updated" notification instead of "New Document"

**Error 4: Email Delivery Failure**
- Portal generates email notification for Michelle
- SMTP server returns error: "Mailbox full"
- Portal logs email failure
- Portal still creates in-app notification (fallback)
- Portal retries email delivery 3 times over 1 hour
- If still failing, portal sends alert to IT Support

**Error 5: Webhook Flood (Rate Limiting)**
- Marketing team bulk-publishes 100 documents in 1 minute
- Seismic sends 100 webhooks in rapid succession
- Portal rate limiter triggers: Max 20 webhooks/second
- Portal responds `429 Too Many Requests` for excess requests
- Portal processes first 20 webhooks normally
- Portal logs alert: "Webhook rate limit exceeded from Seismic"
- Seismic retries rate-limited webhooks after backoff period

**Postconditions:**
- Document metadata cached in portal database
- Notifications created for relevant users
- Email notifications sent (immediate or daily digest)
- Document appears in search results and "Latest Updates"
- Audit log records webhook receipt and processing

**Success Criteria:**
- Webhook processed and acknowledged within 1 second
- Database updates complete within 3 seconds
- In-app notifications appear within 10 seconds
- Email notifications sent within 1 minute (immediate) or 8am next day (daily digest)
- 99.9% webhook delivery success rate
- Zero duplicate notifications for same event

**Acceptance Criteria:**
- [ ] Webhook endpoint validates signature before processing
- [ ] Webhook responds with `200 OK` within 1 second
- [ ] Portal updates cached document metadata in database
- [ ] Portal creates in-app notifications for users matching subscription preferences
- [ ] Portal respects user notification preferences (immediate vs daily digest)
- [ ] Email notifications include document summary, category, and view/download links
- [ ] "Latest Updates" section on homepage displays new documents
- [ ] Dashboard real-time updates via WebSocket when document published
- [ ] Duplicate webhooks detected and ignored (idempotency)
- [ ] Invalid signatures result in `401 Unauthorized` and security alert
- [ ] Document expiration webhook hides document from search
- [ ] Document withdrawal webhook sends urgent alert to past downloaders
- [ ] Webhook processing logged in audit trail
- [ ] Rate limiting prevents webhook flooding

---

### Use Case 4: Generate Document Usage Analytics Report

**Actor:** Emily Zhang (Marketing Manager)
**Goal:** Understand which documents are most used by Client Relations and clients to inform content strategy
**Frequency:** Monthly (scheduled report), Ad-hoc (as needed)
**Priority:** Medium

**Preconditions:**
- Emily is authenticated in portal with "Marketing Manager" role
- Portal has logged document view, download, and share events for at least 30 days
- Seismic bidirectional API allows portal to send usage data back to Seismic

**Main Flow:**

1. **Navigate to Analytics Dashboard**
   - Emily navigates to Portal → "Admin" → "Document Analytics"
   - Portal displays analytics dashboard homepage

2. **View Dashboard Overview KPIs**
   - Portal displays key metrics for last 30 days:
     - **Total Documents:** 145
     - **Total Views:** 2,847
     - **Total Downloads:** 1,235
     - **Total Shares:** 432
     - **Unique Users:** 47 (internal) + 28 (clients)
     - **Most Viewed Document:** "HSBC APAC Equity Fund - Q3 2025 Fact Sheet" (312 views)
     - **Average Downloads per Document:** 8.5

3. **View Top Documents Table**
   - Portal displays "Top 20 Documents by Views (Last 30 Days)":

     | Rank | Document Name | Type | Views | Downloads | Shares | Avg Time Viewed |
     |------|---------------|------|-------|-----------|--------|-----------------|
     | 1 | HSBC APAC Equity Fund - Q3 Fact Sheet | Fact Sheet | 312 | 156 | 48 | 2m 15s |
     | 2 | Q3 2025 Global Market Outlook | Outlook | 287 | 143 | 52 | 3m 40s |
     | 3 | HSBC Sustainable Equity Fund - Fact Sheet | Fact Sheet | 245 | 98 | 31 | 1m 50s |
     | 4 | Fixed Income Strategies - White Paper | Research | 198 | 87 | 22 | 5m 10s |
     | ... | ... | ... | ... | ... | ... | ... |

4. **Filter by Document Type**
   - Emily wants to understand fact sheet performance specifically
   - Emily clicks filter: "Document Type: Fact Sheets"
   - Portal updates table to show only fact sheets
   - Portal displays count: "28 fact sheets analyzed"

5. **View Engagement Trends**
   - Emily switches to "Trends" tab
   - Portal displays line chart: "Document Views Over Time (Last 90 Days)"
   - Chart shows spike in views during month-end (clients reviewing performance reports)
   - Emily identifies seasonal patterns

6. **View User Engagement Breakdown**
   - Emily switches to "Users" tab
   - Portal displays "Top Users by Document Access":

     | User | Role | Views | Downloads | Shares | Last Active |
     |------|------|-------|-----------|--------|-------------|
     | Michelle Lee | Client Relations | 342 | 156 | 78 | Oct 20, 2025 |
     | Sarah Chen | Portfolio Director | 298 | 98 | 12 | Oct 19, 2025 |
     | David Wong | Operations Manager | 187 | 67 | 5 | Oct 18, 2025 |
     | Client: John Smith (ABC Corp) | Client | 45 | 23 | 2 | Oct 20, 2025 |
     | ... | ... | ... | ... | ... | ... |

7. **View Client Engagement**
   - Emily filters to show only client users (external)
   - Portal displays 28 client users with document access
   - Emily sees average client engagement: 15 views/month per client
   - Emily identifies clients who are highly engaged vs. inactive

8. **Identify Content Gaps**
   - Emily switches to "Low Performance" tab
   - Portal displays documents with <10 views in last 30 days
   - Portal suggests: "Consider updating or archiving these documents"
   - Emily identifies 12 outdated documents to review

9. **Export Report**
   - Emily clicks "Export Report" button
   - Portal displays export options:
     - **Format:** Excel | PDF | CSV
     - **Date Range:** Last 30 Days | Last 90 Days | Last Year | Custom
     - **Include:** [ x ] Top Documents, [ x ] User Engagement, [ x ] Trends, [ x ] Low Performance
   - Emily selects: Excel, Last 90 Days, All sections
   - Portal generates Excel file with multiple worksheets:
     - Summary KPIs
     - Top Documents (by views, downloads, shares)
     - User Engagement
     - Trends Chart
     - Low Performance Documents
     - Client Engagement
   - Browser downloads file: "Document_Analytics_Report_2025_Q3.xlsx"

10. **Sync Usage Data to Seismic**
    - Portal has been logging document usage events locally
    - Emily clicks "Sync to Seismic" button (optional manual sync, or automated nightly)
    - Portal calls Seismic API: `POST /analytics/usage`
    - Portal sends aggregated usage data:
      ```json
      {
        "reportPeriod": "2025-09-01 to 2025-09-30",
        "documents": [
          {
            "documentId": "doc_12345",
            "documentName": "HSBC APAC Equity Fund - Q3 Fact Sheet",
            "views": 312,
            "downloads": 156,
            "shares": 48,
            "uniqueUsers": 47,
            "avgTimeViewed": "2m 15s",
            "topUsers": [
              {"email": "michelle.lee@hsbc.com", "views": 23, "downloads": 12},
              {"email": "sarah.chen@hsbc.com", "views": 18, "downloads": 8}
            ]
          },
          {
            "documentId": "doc_67890",
            "documentName": "Q3 2025 Global Market Outlook",
            "views": 287,
            "downloads": 143,
            "shares": 52,
            "uniqueUsers": 42,
            "avgTimeViewed": "3m 40s"
          }
        ]
      }
      ```
    - Seismic receives usage data, updates internal analytics
    - Portal displays confirmation: "✅ Usage data synced to Seismic successfully"

**Alternative Flows:**

**Alt 1: Schedule Automated Report**
- Emily wants to receive monthly analytics report automatically
- Emily clicks "Schedule Report" button
- Portal displays scheduling form:
  - **Frequency:** Monthly (1st of month)
  - **Recipients:** emily.zhang@hsbc.com, marketing-team@hsbc.com
  - **Format:** Excel
  - **Date Range:** Previous month
- Emily saves schedule
- Portal sends email with report attachment on 1st of each month

**Alt 2: Compare Time Periods**
- Emily wants to compare Q3 vs Q2 performance
- Emily selects "Compare Periods" option
- Portal displays side-by-side comparison:
  - Q3 2025: 2,847 views | Q2 2025: 2,134 views (+33% increase)
  - Top document Q3: APAC Equity Fact Sheet | Q2: Global Outlook
- Emily identifies trends and growth areas

**Alt 3: Filter by Client**
- Emily wants to understand ABC Corporation's document engagement
- Emily filters: "Client: ABC Corporation"
- Portal displays documents viewed by ABC Corp users (John Smith)
- Emily sees ABC Corp viewed 45 documents, downloaded 23
- Emily shares insights with Michelle (ABC Corp's Client Relations Manager)

**Exception Flows:**

**Error 1: No Data Available**
- Emily accesses analytics dashboard on Oct 1st (portal just launched)
- Portal has only 2 days of usage data
- Portal displays warning: "⚠️ Insufficient data for meaningful analytics. Report available after 7 days."
- Portal suggests: "Check back on Oct 8th for first weekly report."

**Error 2: Seismic API Sync Failure**
- Emily clicks "Sync to Seismic"
- Portal attempts to call Seismic API
- API request times out
- Portal displays error: "❌ Unable to sync usage data to Seismic. Please try again later."
- Portal logs error for IT team investigation
- Portal offers: "Usage data saved locally and will auto-sync tonight."

**Error 3: Export Failure**
- Emily clicks "Export Report"
- Excel generation fails (server error)
- Portal displays: "❌ Export failed. Please try again."
- Portal offers alternative: "Email report when ready" (background job generates and emails)

**Postconditions:**
- Emily has visibility into document usage patterns
- Content strategy informed by data (which documents are popular, which are ignored)
- Usage data synced to Seismic for vendor's internal analytics
- Low-performing documents identified for review/archival
- Scheduled reports ensure monthly tracking

**Success Criteria:**
- Analytics dashboard displays accurate usage data within 1 hour of events
- Export generates report within 10 seconds
- Seismic API sync completes within 30 seconds

**Acceptance Criteria:**
- [ ] Analytics dashboard displays overview KPIs (Total Documents, Views, Downloads, Shares)
- [ ] "Top Documents" table shows most viewed/downloaded/shared documents with rankings
- [ ] "Trends" tab displays time-series chart of views over time (daily granularity)
- [ ] "Users" tab shows user engagement breakdown (internal staff and clients)
- [ ] Filters allow viewing by: Document Type, Date Range, User Role, Client
- [ ] "Low Performance" tab identifies documents with <10 views in period
- [ ] Export generates Excel report with multiple worksheets (Summary, Top Docs, Trends, Users)
- [ ] "Sync to Seismic" button sends aggregated usage data to Seismic API
- [ ] Schedule report allows automated monthly email delivery
- [ ] Compare periods shows side-by-side metrics for different date ranges
- [ ] Client-specific analytics show document engagement per client organization

---

### Use Case 5: Attach Document to Client Meeting Notes

**Actor:** Michelle Lee (Client Relations Manager)
**Goal:** Attach Seismic marketing materials to client meeting notes for reference and audit trail
**Frequency:** Weekly (after client meetings)
**Priority:** Medium

**Preconditions:**
- Michelle is authenticated in portal
- Michelle has just completed client meeting and is documenting meeting notes
- Portal has "Client Meetings" feature (integrated with Seismic document library)
- Seismic integration is operational

**Main Flow:**

1. **Navigate to Client Meeting Notes**
   - Michelle navigates to Portal → Client Profile (ABC Corporation) → "Meetings" tab
   - Portal displays list of past and upcoming meetings
   - Michelle clicks "➕ Add Meeting Notes" for today's meeting

2. **Enter Meeting Details**
   - Portal displays meeting notes form:
     - **Meeting Date:** 2025-10-20 (auto-populated with today's date)
     - **Meeting Type:** In-Person | Video Call | Phone Call
     - **Attendees (Client):** John Smith (auto-populated), [Add more]
     - **Attendees (HSBC):** Michelle Lee (auto-populated), Sarah Chen (lookup)
     - **Meeting Purpose:** Quarterly Performance Review
     - **Notes:** [Rich text editor]
     - **Action Items:** [Task list]
     - **Attachments:** [Document picker]

3. **Write Meeting Notes**
   - Michelle types meeting notes:
     ```
     Discussed Q3 performance for APAC Equity Mandate.
     - Portfolio returned +8.2% vs benchmark +7.5% (outperformance +70bps)
     - Client satisfied with results
     - Discussed sector positioning: overweight technology, underweight financials
     - Client expressed interest in ESG integration

     Documents shared during meeting:
     - (to be attached)

     Action Items:
     - [ ] Send ESG policy document to client
     - [ ] Schedule follow-up call in Q4
     ```

4. **Attach Documents from Seismic**
   - Michelle clicks "📎 Attach Documents" button
   - Portal displays document picker modal
   - Modal has two tabs:
     - **From Library** (Seismic documents)
     - **Upload File** (local files)

5. **Search Seismic Library**
   - Michelle selects "From Library" tab
   - Michelle searches "APAC equity fact sheet"
   - Portal calls Seismic API: `GET /search?query=APAC+equity+fact+sheet`
   - Portal displays search results:
     - HSBC APAC Equity Fund - Q3 2025 Fact Sheet
     - HSBC APAC Equity Fund - Q2 2025 Fact Sheet
     - HSBC Asia Pacific Equity Strategy - White Paper
   - Portal shows document previews (thumbnails)

6. **Select Documents to Attach**
   - Michelle checks boxes next to:
     - [x] HSBC APAC Equity Fund - Q3 2025 Fact Sheet
     - [x] HSBC ESG Policy (also searched and selected)
   - Michelle clicks "Attach Selected (2)" button
   - Portal adds documents to meeting notes

7. **View Attached Documents**
   - Portal displays attached documents in meeting notes form:

     **Attachments:**
     - 📄 HSBC APAC Equity Fund - Q3 2025 Fact Sheet
       - Source: Seismic | Size: 2.4 MB | Added: Oct 20, 2025
       - [Preview] [Remove]
     - 📄 HSBC ESG Policy
       - Source: Seismic | Size: 1.2 MB | Added: Oct 20, 2025
       - [Preview] [Remove]

8. **Save Meeting Notes**
   - Michelle clicks "Save Meeting Notes" button
   - Portal saves meeting notes to database
   - Portal stores document references (Seismic document IDs, not copies)
   - Portal logs attachment events to audit trail

9. **View Saved Meeting Notes (Later)**
   - Michelle (or Sarah, or Compliance) can view meeting notes later
   - Portal displays meeting notes with attached documents
   - Clicking "Preview" button retrieves document from Seismic API on-demand
   - Ensures always displaying latest approved version (not stale copy)

10. **Compliance Audit (Future)**
    - Compliance team reviews client interactions
    - Compliance accesses ABC Corporation profile
    - Compliance views all meeting notes with attached documents
    - Compliance can verify which documents were shared with client
    - Audit trail shows: Meeting date, attendees, documents shared, who attached documents

**Alternative Flows:**

**Alt 1: Attach Document from "Recently Viewed"**
- Instead of searching, Michelle clicks "Recently Viewed" tab in document picker
- Portal displays Michelle's last 10 viewed documents
- Michelle selects from recent list (faster than searching)

**Alt 2: Attach Document During Meeting**
- Michelle is in video call with client via portal (future feature: video integration)
- Michelle shares screen, previews fact sheet in portal
- Michelle clicks "Attach to Current Meeting" button (in document preview)
- Portal automatically attaches document to meeting notes (if meeting is in progress)

**Alt 3: Share Multiple Documents via Collection**
- Michelle has pre-created document collection "ABC Corp Q3 Review" with 5 documents
- Michelle clicks "Attach Collection" in document picker
- Portal attaches all 5 documents from collection at once
- Saves time for recurring meetings with standard document sets

**Alt 4: Upload Local File (Non-Seismic Document)**
- Michelle wants to attach client's own presentation (not from Seismic)
- Michelle selects "Upload File" tab in document picker
- Michelle uploads "ABC_Corp_Investment_Committee_Presentation.pptx" from desktop
- Portal stores file in portal document storage (not Seismic)
- Both Seismic documents and local uploads visible in meeting notes

**Exception Flows:**

**Error 1: Document Expired Since Meeting**
- Michelle attaches Q2 Fact Sheet during meeting (document is valid)
- One week later, Sarah views meeting notes
- Q2 Fact Sheet has now expired in Seismic
- Portal attempts to load document preview from Seismic API
- Seismic returns "Document expired"
- Portal displays warning: "⚠️ This document has expired since meeting date. Latest version available: Q3 Fact Sheet [View]"

**Error 2: Document Withdrawn (Compliance Issue)**
- Michelle attaches document during meeting
- Later, document is withdrawn due to compliance issue
- Sarah views meeting notes
- Portal detects document is withdrawn
- Portal displays warning: "⚠️ This document has been withdrawn and is no longer available."
- Portal suggests: "Contact Compliance for details."

**Error 3: Seismic API Unavailable**
- Michelle clicks "Attach Documents from Library"
- Portal attempts to call Seismic API
- API times out
- Portal displays: "⚠️ Document library temporarily unavailable. Please try again or upload file directly."
- Michelle uses "Upload File" option as workaround

**Postconditions:**
- Meeting notes saved with attached Seismic documents
- Document references stored (Seismic document IDs)
- Audit trail records which documents were shared with client
- Compliance can review client interactions
- Meeting history provides context for future discussions

**Success Criteria:**
- Michelle can attach documents to meeting notes within 1 minute
- Document picker search returns results within 2 seconds
- Attached documents display correctly in saved meeting notes
- Document preview retrieves latest version from Seismic (not stale copy)

**Acceptance Criteria:**
- [ ] Meeting notes form includes "Attach Documents" button
- [ ] Document picker modal displays with "From Library" and "Upload File" tabs
- [ ] "From Library" tab allows searching Seismic document library
- [ ] "Recently Viewed" quick access displays user's last 10 viewed documents
- [ ] Multiple documents can be selected and attached at once
- [ ] Attached documents display with metadata (name, source, size, date)
- [ ] "Preview" button retrieves document from Seismic API on-demand
- [ ] "Remove" button allows removing attachment before saving
- [ ] Saved meeting notes display attached documents correctly
- [ ] Audit trail logs document attachment events (user, document, timestamp)
- [ ] Expired documents display warning message with link to latest version
- [ ] Withdrawn documents display warning and prevent access
- [ ] "Upload File" tab allows attaching non-Seismic documents (local files)
- [ ] Compliance team can view all meeting notes with attached documents for audit

---

## Integration Method

### MVP Implementation: Custom UI with Bidirectional API

#### Architecture Overview

```
┌─────────────────┐          Webhooks           ┌─────────────────┐
│                 │ ────────────────────────────>│                 │
│   Seismic CMS   │   (Document Published/       │  Client Portal  │
│                 │    Updated/Expired)           │                 │
│                 │                               │                 │
│                 │<────────────────────────────│                 │
└─────────────────┘     REST API Calls          └─────────────────┘
       │             (Search, Download,                  │
       │              Usage Analytics)                   │
       ▼                                                  ▼
┌─────────────────┐                              ┌─────────────────┐
│ Seismic Database│                              │ Portal Database │
│ (Document Store)│                              │ (Metadata Cache)│
└─────────────────┘                              └─────────────────┘
```

#### Component 1: REST API Client (Search, Retrieve, Download)

**Purpose:** Fetch document metadata and content from Seismic on-demand

**Seismic API Base URL:** `https://api.seismic.com/v1` (to be confirmed with vendor)

**Authentication:** OAuth 2.0 Bearer Token (service account)

**API Endpoints Used:**

| Endpoint | Method | Purpose | Frequency |
|----------|--------|---------|-----------|
| `/documents/search` | GET | Search documents by query, filters | On-demand (user search) |
| `/documents/{documentId}` | GET | Fetch document metadata | On-demand (user clicks document) |
| `/documents/{documentId}/content` | GET | Download document binary (PDF) | On-demand (user downloads) |
| `/documents/{documentId}/thumbnail` | GET | Fetch document thumbnail image | On-demand (display in grid) |
| `/documents` | GET | List all documents (for sync) | Background job (nightly) |
| `/categories` | GET | Fetch document categories/tags | Once (on portal startup) |
| `/analytics/usage` | POST | Send usage data back to Seismic | Background job (nightly) |

**Example: Search Documents**

**Request:**
```http
GET https://api.seismic.com/v1/documents/search?query=APAC+equity&assetClass=Equities&documentType=Fact+Sheet&status=approved&limit=20
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Accept: application/json
```

**Response:**
```json
{
  "totalResults": 28,
  "page": 1,
  "pageSize": 20,
  "documents": [
    {
      "documentId": "doc_12345",
      "documentName": "HSBC APAC Equity Fund - Q3 2025 Fact Sheet",
      "documentType": "Fact Sheet",
      "fileFormat": "PDF",
      "fileSize": 2457600,
      "version": "1.0",
      "approvalStatus": "approved",
      "approvedBy": "Emily Zhang",
      "approvedAt": "2025-10-01T10:00:00Z",
      "publishedAt": "2025-10-01T12:00:00Z",
      "expiryDate": "2026-01-01",
      "visibility": "client-facing",
      "categories": ["Equities", "Fact Sheet", "APAC", "Funds"],
      "tags": ["Q3", "2025", "Equity", "APAC", "Fund", "Performance"],
      "assetClasses": ["Equities"],
      "regions": ["APAC"],
      "description": "Quarterly fact sheet for HSBC APAC Equity Fund, including performance, holdings, and commentary.",
      "thumbnailUrl": "https://api.seismic.com/v1/documents/doc_12345/thumbnail",
      "downloadUrl": "https://api.seismic.com/v1/documents/doc_12345/content",
      "metadata": {
        "author": "Marketing Team",
        "fundCode": "HSBC-APAC-EQ-001",
        "language": "en",
        "pageCount": 4
      }
    },
    {
      "documentId": "doc_67890",
      "documentName": "HSBC Asia Pacific Equity Strategy - White Paper",
      "documentType": "Research",
      "fileFormat": "PDF",
      "fileSize": 4587123,
      "version": "2.0",
      "approvalStatus": "approved",
      "approvedAt": "2025-09-15T14:00:00Z",
      "publishedAt": "2025-09-15T16:00:00Z",
      "expiryDate": "2026-09-15",
      "visibility": "client-facing",
      "categories": ["Equities", "Research", "APAC"],
      "tags": ["Equity", "APAC", "Strategy", "White Paper", "Long-term"],
      "assetClasses": ["Equities"],
      "regions": ["APAC"],
      "description": "In-depth analysis of HSBC's APAC equity investment strategy, covering themes, sectors, and positioning.",
      "thumbnailUrl": "https://api.seismic.com/v1/documents/doc_67890/thumbnail",
      "downloadUrl": "https://api.seismic.com/v1/documents/doc_67890/content"
    }
  ]
}
```

**Example: Download Document Content**

**Request:**
```http
GET https://api.seismic.com/v1/documents/doc_12345/content
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Accept: application/pdf
```

**Response:**
```
HTTP/1.1 200 OK
Content-Type: application/pdf
Content-Disposition: attachment; filename="HSBC_APAC_Equity_Fund_Q3_2025_Fact_Sheet.pdf"
Content-Length: 2457600

[Binary PDF content]
```

**Example: Send Usage Analytics to Seismic**

**Request:**
```http
POST https://api.seismic.com/v1/analytics/usage
Authorization: Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...
Content-Type: application/json

{
  "reportPeriod": {
    "startDate": "2025-09-01",
    "endDate": "2025-09-30"
  },
  "source": "HSBC AM Client Portal",
  "documents": [
    {
      "documentId": "doc_12345",
      "views": 312,
      "downloads": 156,
      "shares": 48,
      "uniqueUsers": 47,
      "avgTimeViewed": "2m 15s",
      "topUsers": [
        {"userId": "user_michelle_lee", "views": 23, "downloads": 12},
        {"userId": "user_sarah_chen", "views": 18, "downloads": 8}
      ],
      "clientViews": 87,
      "clientDownloads": 34
    },
    {
      "documentId": "doc_67890",
      "views": 287,
      "downloads": 143,
      "shares": 52,
      "uniqueUsers": 42,
      "avgTimeViewed": "3m 40s"
    }
  ]
}
```

**Response:**
```json
{
  "status": "success",
  "message": "Usage analytics received successfully",
  "documentsProcessed": 2,
  "timestamp": "2025-10-01T08:00:00Z"
}
```

---

#### Component 2: Webhook Receiver (Real-Time Updates)

**Purpose:** Receive real-time notifications when documents are published, updated, or expired in Seismic

**Webhook Endpoint:** `https://portal.hsbc.com/api/webhooks/seismic`

**Authentication:** HMAC SHA-256 signature in `X-Seismic-Signature` header (or API Key)

**Event Types Supported:**

| Event Type | Description | Trigger Condition |
|------------|-------------|-------------------|
| `document.published` | New document published | Document approved and published in Seismic |
| `document.updated` | Document updated (new version) | Existing document updated with new version |
| `document.expired` | Document reached expiry date | Document expiry date reached |
| `document.withdrawn` | Document withdrawn (compliance) | Compliance issue, document withdrawn |
| `document.deleted` | Document permanently deleted | Document removed from Seismic |
| `category.created` | New category created | New document category added |
| `category.updated` | Category renamed/modified | Category metadata changed |

**Webhook Payload Example:**

See Use Case 3 for detailed webhook payload example.

**Webhook Processing Flow:**

1. **Receive & Validate**
   - Extract `X-Seismic-Signature` header
   - Compute HMAC SHA-256 of request body
   - Compare signatures
   - If mismatch: Respond `401 Unauthorized`, log security alert
   - If match: Proceed

2. **Acknowledge Immediately**
   - Respond `200 OK` within 1 second
   - Prevents retry due to timeout

3. **Parse & Process**
   - Parse JSON payload
   - Extract `documentId` and `eventType`
   - Update portal database (cache document metadata)
   - Update search index (Elasticsearch)

4. **Generate Notifications**
   - Query user subscription preferences
   - Create in-app notifications
   - Send email notifications (immediate or daily digest)

5. **Idempotency Check**
   - Store processed webhook IDs in Redis for 24 hours
   - Skip duplicate webhooks

**Error Handling:**

- **Invalid Signature:** Respond `401`, log security alert
- **Duplicate Webhook:** Respond `200 OK`, skip processing
- **Database Error:** Respond `200 OK`, queue for retry (Redis), background job retries
- **Rate Limit Exceeded:** Respond `429`, Seismic retries with backoff

---

#### Component 3: Custom Portal UI

**Portal UI Components:**

1. **Document Library Homepage**
   - Search bar with autocomplete
   - Category filter buttons (Asset Class, Document Type, Region, Date)
   - Document grid with cards (thumbnail, title, metadata, quick actions)
   - "Recommended for You" section (personalized)
   - "Recently Viewed" section (user history)
   - "Most Popular This Month" section (analytics-driven)

2. **Document Preview Modal**
   - Inline PDF viewer (use PDF.js or similar library)
   - Page navigation, zoom controls
   - Download button
   - Share button (email, copy link)
   - Print button
   - Close button

3. **Document Detail Page**
   - Full document metadata display
   - Version history (if multiple versions exist)
   - Related documents (by tag similarity)
   - Usage statistics (views, downloads) for internal users
   - Comments section (future enhancement)

4. **Analytics Dashboard** (Marketing Manager view)
   - Overview KPIs (Total Documents, Views, Downloads, Shares)
   - Top Documents table
   - User Engagement breakdown
   - Trends chart (time-series)
   - Low Performance documents list
   - Export report button

5. **Document Picker Modal** (for attaching to meeting notes)
   - "From Library" tab (search Seismic)
   - "Recently Viewed" tab (quick access)
   - "Upload File" tab (local uploads)
   - Multi-select checkbox
   - "Attach Selected" button

**Real-Time Updates:**

- WebSocket connection for dashboard real-time refresh
- When webhook received, portal pushes update to connected clients
- "Latest Updates" badge appears with new document count

---

## Data Requirements

### Document Metadata (Cached in Portal)

Portal caches document metadata for fast search and offline resilience.

| Data Field | Data Type | Update Frequency | Retention | Source | Priority |
|------------|-----------|------------------|-----------|--------|----------|
| Document ID | String | Once (publication) | Permanent | Seismic API | Critical |
| Document Name | String | On update (webhook) | Permanent | Seismic API | Critical |
| Document Type | String | Once (publication) | Permanent | Seismic API | Critical |
| File Format | String | Once (publication) | Permanent | Seismic API | Critical |
| File Size | Integer (bytes) | On update (webhook) | Permanent | Seismic API | High |
| Version | String | On update (webhook) | Permanent | Seismic API | High |
| Approval Status | Enum | On update (webhook) | Permanent | Seismic API | Critical |
| Approved By | String | Once (approval) | Permanent | Seismic API | Medium |
| Approved At | Timestamp | Once (approval) | Permanent | Seismic API | Medium |
| Published At | Timestamp | Once (publication) | Permanent | Seismic API | High |
| Expiry Date | Date | On update (webhook) | Permanent | Seismic API | Critical |
| Visibility | Enum | On update (webhook) | Permanent | Seismic API | Critical |
| Categories | Array | On update (webhook) | Permanent | Seismic API | High |
| Tags | Array | On update (webhook) | Permanent | Seismic API | High |
| Asset Classes | Array | Once (publication) | Permanent | Seismic API | High |
| Regions | Array | Once (publication) | Permanent | Seismic API | High |
| Description | Text | On update (webhook) | Permanent | Seismic API | Medium |
| Thumbnail URL | String | Once (publication) | Permanent | Seismic API | Medium |
| Download URL | String | On update (webhook) | Permanent | Seismic API | Critical |
| Author | String | Once (publication) | Permanent | Seismic API | Low |
| Metadata | JSON Object | On update (webhook) | Permanent | Seismic API | Low |

**Retention Policy:**
- **Active Documents:** Cached indefinitely (updated real-time via webhook)
- **Expired Documents:** Cached for 2 years (compliance), hidden from search unless toggled
- **Deleted Documents:** Removed from cache immediately (when webhook received)
- **Usage Analytics:** Retained for 3 years (compliance audit trail)

**Data Volume Estimates:**
- **Total Documents in Seismic:** 500-1000
- **Active (Non-Expired) Documents:** 300-500
- **New Documents per Month:** 20-30
- **Document Updates per Month:** 10-15
- **Webhook Events per Day:** 2-5
- **User Searches per Day:** 200-500
- **Document Downloads per Day:** 100-300

---

## Non-Functional Requirements

### Performance Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Document Search Response** | < 2 seconds | Time to display search results (API query + render) |
| **Document Preview Load** | < 3 seconds | Time to display PDF in inline viewer |
| **Document Download** | < 5 seconds | Time to download typical document (<10MB) |
| **Thumbnail Load** | < 1 second | Time to display document thumbnail image |
| **Webhook Acknowledgement** | < 1 second | Time to respond `200 OK` to Seismic |
| **Webhook Processing** | < 3 seconds | Time to update cache and generate notifications |
| **Document Library Page Load** | < 3 seconds | Time to display document library homepage |
| **Analytics Dashboard Load** | < 4 seconds | Time to display analytics dashboard with charts |

### Reliability Requirements

| Requirement | Target | Measurement |
|-------------|--------|-------------|
| **Seismic API Availability** | > 99.0% | Seismic API uptime (vendor responsibility) |
| **Webhook Delivery Success Rate** | > 99.5% | Webhooks acknowledged / webhooks sent |
| **Portal Uptime** | > 99.9% | Portal webhook endpoint availability |
| **Data Synchronization Accuracy** | > 99.9% | Cached metadata matches Seismic source |
| **Search Result Accuracy** | > 95% | Relevant results in top 10 for user queries |

**Failure Handling:**

- **Seismic API Down:** Portal displays cached documents with staleness warning ("Data as of Oct 20 09:00 - Live search unavailable")
- **Webhook Delivery Failure:** Seismic retries with exponential backoff (1min, 5min, 15min)
- **Database Failure:** Portal queues webhook for retry (Redis), background job retries every 1 minute
- **Document Preview Failure:** Display "Download" button as fallback
- **Download Failure:** Offer "Request via Email" option (portal emails document link)

**Backup Data Sync:**

- Background job syncs all documents from Seismic nightly (2am HKT)
- Compares cached metadata with Seismic source
- Identifies discrepancies and updates cache
- Ensures eventual consistency even if webhooks missed

### Security Requirements

| Requirement | Implementation |
|-------------|----------------|
| **Webhook Authentication** | HMAC SHA-256 signature validation OR API Key (to be confirmed with Seismic) |
| **API Authentication** | OAuth 2.0 Bearer Token (service account) |
| **Token Refresh** | Automatic token refresh before expiry (OAuth refresh token) |
| **HTTPS Encryption** | TLS 1.3 for all API and webhook traffic |
| **Role-Based Access Control (RBAC)** | Portal enforces document visibility based on user role (client vs internal) |
| **Document Visibility Enforcement** | "Internal Only" documents hidden from client users automatically |
| **Audit Logging** | All document views, downloads, shares logged with timestamp and user |
| **Secrets Management** | Seismic API credentials stored in GCP Secret Manager (not in code) |
| **Rate Limiting** | Max 20 webhooks/second from Seismic to prevent flooding |
| **IP Whitelisting** | Seismic webhook endpoint only accepts requests from Seismic IPs (to be provided by vendor) |

**Data Privacy:**

- Document metadata may contain PII (author names, client-specific documents)
- Portal database encrypted at rest (GCP Cloud SQL encryption)
- Data access logged for compliance audit trail
- GDPR/PDPA compliance for document access tracking

### Scalability Requirements

| Requirement | Target | Notes |
|-------------|--------|-------|
| **Concurrent Users** | 100 users | Portal users searching/browsing simultaneously |
| **Documents Supported** | 5,000 documents | Portal can cache and search up to 5,000 documents |
| **Search Response Time** | < 2 seconds | Even with 5,000 documents in index |
| **Webhook Processing Throughput** | 20 webhooks/second | Rate limit prevents overload |
| **Storage for Cached Metadata** | 10 GB | Estimated storage for 5,000 documents × 2KB metadata each |

---

## Open Questions

### Critical (Required for MVP Planning)

#### 1. Seismic API Access

**Question:** Does HSBC have access to Seismic REST APIs, or only UI-based access?

**Context:** The recommended custom UI approach depends on API availability. If APIs are not available or require additional licensing, we may need to fall back to iframe embedding or negotiate API enablement.

**Impact:**
- If **No API access**: Must use iframe embedding (Option 1) or negotiate API access with vendor
- If **Limited API access**: May need to adjust scope (read-only vs bidirectional)
- If **Full API access**: Can proceed with custom UI as designed

**Owner:** Wilson TAI (Lead Solution Architect) / HSBC Seismic Admin Team
**Decision Needed By:** Week 1
**Recommendation:** Schedule discovery call with Seismic vendor to confirm API availability, documentation, authentication method, and rate limits.

---

#### 2. Seismic Webhook Support

**Question:** Does Seismic support outbound webhooks for document lifecycle events (published, updated, expired)?

**Context:** Real-time notifications are a key value proposition. Webhooks enable instant portal updates without polling. If webhooks are not supported, we need alternative (nightly batch sync, less responsive).

**Impact:**
- If **Webhooks supported**: Real-time updates (<10 seconds), proactive notifications
- If **No webhooks**: Nightly batch sync (updates once per day), less responsive UX

**Owner:** Wilson TAI / HSBC Seismic Admin Team
**Decision Needed By:** Week 1
**Recommendation:** Confirm webhook support, configuration steps, authentication method, event types available, and webhook delivery guarantees.

---

#### 3. Document Visibility Rules

**Question:** How does Seismic categorize documents as "Client-Facing" vs "Internal Only"? Is there a standard field/tag?

**Context:** Portal must enforce strict visibility rules to prevent clients from accessing internal-only documents. Need to understand Seismic's taxonomy.

**Impact:**
- If **Standard field exists**: Portal can filter documents via API query (`visibility=client-facing`)
- If **No standard field**: Portal must rely on custom tags or manual categorization (error-prone)

**Owner:** HSBC Marketing Team / Seismic Admin Team
**Decision Needed By:** Week 1
**Recommendation:** Review Seismic document metadata schema, identify visibility field, and establish governance process for tagging new documents.

---

#### 4. Seismic Licensing Costs

**Question:** What are the per-user licensing costs for Seismic, and how many licenses are currently available?

**Context:** Custom API approach reduces license requirements (only content managers need full Seismic licenses). Need to understand cost implications and ROI.

**Impact:**
- If **Limited licenses available**: Custom API approach saves costs (50+ users × $150/month = $90K/year saved)
- If **Licenses expensive**: Strengthens business case for custom UI
- If **Unlimited licenses**: Iframe embedding might be considered, but still has UX downsides

**Owner:** HSBC Procurement / Finance Team
**Decision Needed By:** Week 2
**Recommendation:** Obtain Seismic licensing agreement, understand per-user costs, and calculate ROI for custom API vs full licensing.

---

#### 5. Client Access Requirements

**Question:** Should clients (external users) have access to Seismic document library via portal, or only internal staff?

**Context:** Use Case 2 assumes clients can browse marketing materials. Need confirmation that this is required for MVP.

**Impact:**
- If **Yes (client access required)**: Must use API approach (clients cannot have Seismic licenses)
- If **No (internal only)**: Simplifies security model, but reduces value proposition

**Owner:** HSBC Product Team / Client Relations Team
**Decision Needed By:** Week 1
**Recommendation:** Confirm client self-service is MVP requirement. If yes, API approach is mandatory.

---

### Important (Required for Detailed Design)

#### 6. Document Categories and Tags

**Question:** What is the complete taxonomy of document categories, asset classes, regions, and document types used in Seismic?

**Context:** Portal filters depend on understanding Seismic's categorization system. Need full list of categories for filter dropdowns.

**Impact:** Affects filter UI design and search query construction.

**Owner:** HSBC Marketing Team / Seismic Admin Team
**Decision Needed By:** Month 1
**Recommendation:** Export full taxonomy from Seismic, document categories/tags, and establish governance process for maintaining taxonomy.

---

#### 7. Document Approval Workflow

**Question:** How does Seismic's document approval workflow work? What approval statuses exist (draft, pending approval, approved, rejected)?

**Context:** Portal should only display "Approved" documents. Need to understand approval states for filtering.

**Impact:** Affects document filtering logic and compliance enforcement.

**Owner:** HSBC Marketing Team / Compliance Team
**Decision Needed By:** Month 1
**Recommendation:** Document approval workflow stages, approval roles, and SLAs for approval process.

---

#### 8. Document Expiration Policy

**Question:** How are document expiry dates set in Seismic? Who is responsible for updating expiry dates?

**Context:** Portal must hide expired documents from client view. Need to understand expiration rules and governance.

**Impact:** Affects document filtering logic and compliance enforcement.

**Owner:** HSBC Marketing Team / Compliance Team
**Decision Needed By:** Month 1
**Recommendation:** Document expiration policy, default expiry periods by document type, and process for extending expiry dates.

---

#### 9. Usage Analytics Requirements

**Question:** What usage analytics does Seismic need from portal (views, downloads, shares)? What format/frequency?

**Context:** Use Case 4 assumes portal sends usage data back to Seismic. Need to understand Seismic's analytics API requirements.

**Impact:** Affects bidirectional API integration scope and background job design.

**Owner:** HSBC Marketing Team / Seismic Vendor
**Decision Needed By:** Month 1
**Recommendation:** Confirm Seismic analytics API exists, obtain documentation, and agree on data format and sync frequency (nightly vs real-time).

---

#### 10. Document Search Capabilities

**Question:** Does Seismic API support full-text search within document content (OCR for scanned PDFs), or only metadata search?

**Context:** Users may want to search for specific terms within document content, not just titles/descriptions.

**Impact:** Affects search functionality scope (metadata-only vs full-text).

**Owner:** HSBC Seismic Admin Team / Seismic Vendor
**Decision Needed By:** Month 1
**Recommendation:** Confirm search API capabilities. If full-text not supported by Seismic, consider implementing in portal using Elasticsearch.

---

#### 11. Document Versioning

**Question:** How does Seismic handle document versions? Can portal display version history?

**Context:** Users may want to reference older versions of documents (e.g., Q2 vs Q3 fact sheets).

**Impact:** Affects document detail page design and API query requirements.

**Owner:** HSBC Marketing Team / Seismic Admin Team
**Decision Needed By:** Month 1
**Recommendation:** Document versioning policy, API support for retrieving version history, and UX for displaying multiple versions.

---

#### 12. Thumbnail Generation

**Question:** Does Seismic auto-generate document thumbnails (first page preview), or must portal generate thumbnails?

**Context:** Document library displays thumbnails for visual browsing. Need to understand if Seismic provides thumbnails via API.

**Impact:** Affects implementation effort (use Seismic thumbnails vs generate in portal).

**Owner:** HSBC Seismic Admin Team / Seismic Vendor
**Decision Needed By:** Month 1
**Recommendation:** Confirm thumbnail API availability. If not provided by Seismic, implement thumbnail generation in portal (use PDF library to render first page).

---

### Nice to Have (Can Be Deferred)

#### 13. Document Collections (Curated)

**Question:** Does Seismic support document collections (curated sets of related documents), or must portal implement this feature?

**Context:** Use Case 2 shows curated collections ("Your Funds"). Nice to have for MVP, not critical.

**Impact:** Affects implementation effort (use Seismic feature vs build in portal).

**Owner:** HSBC Marketing Team
**Decision Needed By:** Month 2
**Recommendation:** Defer collections to post-MVP if Seismic doesn't support. MVP can use search filters as alternative.

---

#### 14. Document Comments and Feedback

**Question:** Should portal allow users to comment on documents or provide feedback (thumbs up/down)?

**Context:** Marketing team may want user feedback for content improvement. Nice to have, not MVP critical.

**Impact:** Affects post-MVP roadmap and database schema.

**Owner:** HSBC Marketing Team / Product Team
**Decision Needed By:** Month 2
**Recommendation:** Defer comments to post-MVP Phase 2. MVP can include simple "Helpful? Yes/No" button.

---

#### 15. Document Translation

**Question:** Are Seismic documents available in multiple languages (English, Chinese)? Should portal support language filtering?

**Context:** HSBC AM serves clients across Asia, some may prefer Chinese language materials.

**Impact:** Affects filter UI and search functionality.

**Owner:** HSBC Marketing Team
**Decision Needed By:** Month 2
**Recommendation:** Defer multi-language support to post-MVP. MVP uses English only. Phase 2 adds language filter if Seismic supports multilingual documents.

---

#### 16. Document Sharing Restrictions

**Question:** Should portal enforce restrictions on document sharing (e.g., "cannot be shared externally", "watermark with recipient name")?

**Context:** Some documents may have sharing restrictions for compliance reasons.

**Impact:** Affects share functionality design and compliance enforcement.

**Owner:** HSBC Compliance Team / Legal Team
**Decision Needed By:** Month 3
**Recommendation:** Defer advanced sharing restrictions to post-MVP. MVP allows sharing for "Client-Facing" documents only (no restrictions within that category).

---

#### 17. Integration with Email Marketing

**Question:** Should portal integrate with email marketing platforms (e.g., Mailchimp, HubSpot) for document distribution campaigns?

**Context:** Marketing team may want to send document newsletters to client lists.

**Impact:** Affects post-MVP roadmap and integration scope.

**Owner:** HSBC Marketing Team
**Decision Needed By:** Month 3
**Recommendation:** Defer email marketing integration to post-MVP Phase 3. MVP uses manual email sharing via portal.

---

#### 18. Mobile App Offline Access

**Question:** Should portal mobile app allow offline document access (download for offline viewing)?

**Context:** Client Relations may want to access documents on flights or in areas with poor connectivity.

**Impact:** Affects mobile app design and offline storage requirements.

**Owner:** HSBC Product Team / Client Relations Team
**Decision Needed By:** Month 3
**Recommendation:** Defer offline access to post-MVP. MVP uses online-only access via mobile web.

---

## Risks and Mitigations

| Risk | Likelihood | Impact | Mitigation |
|------|------------|--------|------------|
| **Seismic APIs not available** | Medium | High | Conduct early API discovery call with Seismic vendor. If APIs unavailable, negotiate enablement or fall back to iframe embedding. |
| **Webhook support not available** | Medium | Medium | Confirm webhook support in Week 1. If unavailable, implement nightly batch sync approach (less responsive but functional). |
| **Document visibility rules unclear** | Medium | High | Engage Marketing and Compliance teams in Week 1 to document visibility taxonomy and governance process. |
| **Seismic licensing costs too high** | Low | Medium | Validate licensing costs in Week 2. If prohibitive, strengthen business case for custom API (ROI within 6-12 months). |
| **Client access not required for MVP** | Low | Medium | Confirm client access requirement with Product team in Week 1. If not required, simplifies scope (internal-only access). |
| **Document search performance poor** | Medium | Medium | Implement portal-side search index (Elasticsearch) to supplement Seismic API search if needed. |
| **Thumbnail generation not supported** | Medium | Low | Implement thumbnail generation in portal using PDF.js library to render first page as image. |
| **Usage analytics API not available** | Low | Low | If Seismic doesn't provide analytics API, defer analytics sync to post-MVP. Portal can still track usage internally. |
| **Document expiration enforcement inconsistent** | Medium | High | Implement portal-side expiration checking (don't rely solely on Seismic). Background job checks expiry dates daily. |
| **User adoption resistance** | Medium | Medium | Conduct user training sessions before go-live. Emphasize time savings (no separate Seismic login) and mobile access benefits. |

---

## Dependencies

| Dependency | Description | Owner | Status | Deadline |
|------------|-------------|-------|--------|----------|
| **Seismic API Access** | REST API credentials and documentation | HSBC Seismic Admin | Pending | Week 1 |
| **Webhook Configuration** | Webhook endpoint registration in Seismic | HSBC Seismic Admin | Pending | Week 2 |
| **Service Account** | Dedicated service account for API authentication | HSBC IT Security | Pending | Week 2 |
| **Document Taxonomy** | Complete list of categories, tags, asset classes | HSBC Marketing Team | Pending | Month 1 |
| **Visibility Governance** | Process for tagging documents as client-facing vs internal | HSBC Marketing/Compliance | Pending | Month 1 |
| **PDF Viewer Library** | License for PDF.js or similar inline PDF viewer | HSBC IT Procurement | Pending | Month 1 |
| **Document Storage** | GCP Cloud Storage for local document uploads (non-Seismic) | HSBC IT Infrastructure | Pending | Month 1 |
| **Search Index** | Elasticsearch or Cloud Search for document indexing | HSBC IT Infrastructure | Pending | Month 2 |
| **Email Infrastructure** | SMTP server for notification emails | HSBC IT Infrastructure | Available | - |
| **WebSocket Infrastructure** | Real-time dashboard updates | HSBC IT Infrastructure | Pending | Month 2 |

---

## Success Criteria

### MVP Success Criteria (Q4 2025)

**Functional Success:**
- [ ] Portal displays Seismic document library with search and filters
- [ ] Users can search documents by text query, asset class, document type, region
- [ ] Document preview displays PDF inline without download (using PDF.js or similar)
- [ ] Users can download documents (retrieve from Seismic API)
- [ ] Users can share documents via email (with audit trail)
- [ ] Client users can access "Client-Facing" documents only (Internal-only documents hidden)
- [ ] Webhook integration delivers real-time notifications when documents published/updated/expired
- [ ] Email notifications sent to subscribed users when new documents match their preferences
- [ ] Analytics dashboard displays document usage metrics (views, downloads, shares)
- [ ] Portal sends usage data back to Seismic nightly (bidirectional integration)

**Performance Success:**
- [ ] Document search returns results < 2 seconds (95% of queries)
- [ ] Document preview loads < 3 seconds (95% of requests)
- [ ] Document download completes < 5 seconds for typical documents (<10MB)
- [ ] Webhook acknowledgement < 1 second (99% of requests)

**Reliability Success:**
- [ ] Webhook delivery success rate > 99.5%
- [ ] Data synchronization accuracy > 99.9% (cached metadata vs Seismic source)
- [ ] Portal uptime > 99.9%
- [ ] Search result relevance > 90% (user feedback)

**User Adoption Success:**
- [ ] 70% of Client Relations users access documents via portal (vs logging into Seismic directly)
- [ ] 40% reduction in "document request" emails to Marketing team (clients self-serve)
- [ ] 50% of clients (external users) access document library at least once per quarter
- [ ] User satisfaction score > 4.0/5.0 in post-launch survey

**Cost Savings:**
- [ ] Reduce Seismic licenses by 50% (from 50 to 25 full licenses, save $45K/year)
- [ ] ROI: Cost savings cover custom development effort within 12 months

### Post-MVP Success Criteria (H1 2026)

**Enhanced Features:**
- [ ] Advanced search (natural language, full-text within documents)
- [ ] Personalized document collections ("My Library", "ABC Corp Q3 Review")
- [ ] Machine learning recommendations (suggest documents based on user behavior)
- [ ] Document comments and feedback (thumbs up/down, star ratings)
- [ ] Multilingual document support (English, Chinese)
- [ ] Integration with Appian workflows (attach Seismic documents to mandate onboarding)
- [ ] Integration with meeting notes (attach documents to client meeting records)

**Advanced Analytics:**
- [ ] Engagement heatmaps (which sections of documents are most read)
- [ ] A/B testing for document effectiveness
- [ ] Client journey analysis (document viewing patterns leading to mandate decisions)

---

## Next Steps

### Immediate Actions (Week 1)

1. **Schedule Seismic Discovery Call**
   - **Owner:** Wilson TAI
   - **Participants:** HSBC Seismic Admin Team, Seismic Vendor, Project Team
   - **Objective:** Confirm API availability, webhook support, authentication method, documentation
   - **Deliverable:** API access confirmed, credentials requested, webhook configuration details

2. **Document Visibility Governance Workshop**
   - **Owner:** HSBC Marketing Team + Compliance Team
   - **Objective:** Define visibility taxonomy (client-facing vs internal-only), establish governance process
   - **Deliverable:** Visibility governance document, tagging process, compliance review workflow

3. **Confirm Client Access Requirement**
   - **Owner:** HSBC Product Team
   - **Objective:** Validate that client self-service document access is MVP requirement
   - **Deliverable:** Confirmation that clients will access document library via portal (if yes, API approach is mandatory)

### Month 1 Actions

4. **Design Document Library UI**
   - **Owner:** UX Designer
   - **Objective:** Create mockups for document library, search interface, preview modal, analytics dashboard
   - **Deliverable:** Figma mockups reviewed and approved by stakeholders

5. **Design API Integration Architecture**
   - **Owner:** Technical Lead
   - **Objective:** Design API wrapper for Seismic REST API, webhook receiver, caching strategy
   - **Deliverable:** Technical design document for Seismic integration

6. **Test API Access**
   - **Owner:** Developer
   - **Objective:** Verify API credentials work, test search, retrieve, download operations
   - **Deliverable:** API test script with sample requests/responses

7. **Export Document Taxonomy**
   - **Owner:** HSBC Marketing Team
   - **Objective:** Export full list of categories, tags, asset classes, document types from Seismic
   - **Deliverable:** Taxonomy spreadsheet with definitions and usage guidelines

### Month 2 Actions (Development)

8. **Implement API Client**
   - **Owner:** Backend Developer
   - **Deliverable:** Seismic API wrapper class with search, retrieve, download, analytics methods

9. **Implement Webhook Receiver**
   - **Owner:** Backend Developer
   - **Deliverable:** Webhook endpoint with signature validation, event processing, notification generation

10. **Implement Document Library UI**
    - **Owner:** Frontend Developer
    - **Deliverable:** Document library homepage, search interface, filter controls, document cards

11. **Implement PDF Preview**
    - **Owner:** Frontend Developer
    - **Deliverable:** Inline PDF viewer using PDF.js, with zoom, page navigation, download

12. **Implement Analytics Dashboard**
    - **Owner:** Full-Stack Developer
    - **Deliverable:** Analytics dashboard for Marketing team with usage metrics and export

### Month 3 Actions (Testing & Launch)

13. **Integration Testing**
    - **Owner:** QA Team
    - **Deliverable:** Test scenarios covering all use cases, end-to-end testing with Seismic sandbox

14. **User Acceptance Testing (UAT)**
    - **Owner:** HSBC Marketing Team + Client Relations Team
    - **Deliverable:** UAT sign-off with no critical issues

15. **Production Deployment**
    - **Owner:** DevOps Team
    - **Deliverable:** Portal deployed to production with Seismic integration live

16. **User Training**
    - **Owner:** Training Team
    - **Deliverable:** Training sessions conducted for Client Relations and Marketing teams, user guides published

---

## Appendix: Document Categorization Best Practices

### Recommended Seismic Taxonomy

**Asset Classes:**
- Equities
- Fixed Income
- Alternatives (Private Equity, Hedge Funds, Real Estate, Infrastructure)
- Multi-Asset
- Cash / Money Market

**Regions:**
- Global
- APAC (Asia-Pacific)
- EMEA (Europe, Middle East, Africa)
- Americas (North America, Latin America)
- Country-specific (China, Hong Kong, Singapore, etc.)

**Document Types:**
- Fact Sheet (fund fact sheets, quarterly updates)
- Performance Report (monthly, quarterly, annual performance)
- Investment Outlook (market commentary, strategy outlooks)
- Research (white papers, thematic research, sector analysis)
- Pitch Deck (sales presentations, proposals)
- Firm Overview (corporate brochures, team bios, awards)
- Regulatory (prospectuses, KIIDs, AIFs)
- ESG (ESG policies, sustainability reports, impact reports)

**Visibility:**
- Client-Facing (approved for external distribution)
- Internal Only (internal use, not for clients)
- Confidential (restricted access, executive only)

**Approval Status:**
- Draft (not approved, not visible in portal)
- Pending Approval (under review, not visible in portal)
- Approved (approved for distribution, visible in portal)
- Expired (past expiry date, hidden from portal)
- Withdrawn (compliance issue, removed from portal)

### Governance Process

**Document Publication Workflow:**
1. Marketing creates document in Seismic (status: Draft)
2. Marketing submits for approval (status: Pending Approval)
3. Compliance reviews and approves (status: Approved)
4. Seismic sends webhook to portal: `document.published`
5. Portal caches document metadata and displays in library
6. Users can search, preview, download document

**Document Expiration Workflow:**
1. Seismic monitors expiry dates (scheduled job)
2. When expiry date reached, Seismic sends webhook: `document.expired`
3. Portal receives webhook, updates document status to Expired
4. Portal hides document from search results (unless "Show Expired" toggled)
5. Marketing team receives alert to create updated version

**Document Withdrawal Workflow (Compliance Issue):**
1. Compliance identifies issue with published document
2. Compliance withdraws document in Seismic (status: Withdrawn)
3. Seismic sends urgent webhook: `document.withdrawn`
4. Portal receives webhook, immediately removes document from search
5. Portal sends alert to all users who downloaded document
6. Portal prevents further downloads/shares
7. Marketing creates corrected version and re-publishes

---

**END OF DOCUMENT**

**Document Status:** Draft v1.0 - Ready for stakeholder review

**Next Review:** Upon receipt of Seismic API access confirmation and taxonomy documentation

**Sign-Off Required From:**
- Wilson C W TAI (Lead Solution Architect)
- HSBC Seismic Admin Team Lead
- HSBC Marketing Manager (Emily Zhang)
- HSBC Client Relations Manager (Michelle Lee)
- HSBC Compliance Team Lead
