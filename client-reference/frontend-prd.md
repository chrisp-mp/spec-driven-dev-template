# HSBC Client Portal - Frontend Product Requirements Document

**Version:** 1.0
**Date:** 2025-10-10
**Status:** Ready for Development
**Target User:** Super User (Full Access)

---

## Table of Contents

1. [Executive Summary](#executive-summary)
2. [HSBC Brand Guidelines](#hsbc-brand-guidelines)
3. [Application Architecture](#application-architecture)
4. [Navigation & Layout](#navigation--layout)
5. [Module Specifications](#module-specifications)
6. [Component Library](#component-library)
7. [Data & API Integration](#data--api-integration)
8. [Technical Requirements](#technical-requirements)

---

## Executive Summary

### Purpose

Build a modern, responsive web application for the HSBC Client Portal MVP that provides unified access to client data, mandate workflows, performance analytics, and reporting. The initial version will support a **super user persona** with full access to all modules.

### Scope

**7 Core Modules:**
1. ✅ **Login & Authentication** - SSO integration with HSBC OpenAM
2. ✅ **Client Document Inventory** - Secure document repository
3. ✅ **Mandate Onboarding Dashboard** - Workflow status tracking
4. ✅ **KPI Management Dashboard** - Performance analytics
5. ✅ **Client Reporting** - Report generation and distribution
6. 🔄 **Fees & Billing** - Fee calculation and invoice management (TBC)
7. 🔄 **Product Development Lifecycles** - Product lifecycle tracking (TBC)

### Design Principles

- **Simple First**: Start with core functionality, iterate to add complexity
- **HSBC Brand Compliance**: Strict adherence to HSBC brand guidelines
- **Responsive**: Mobile-tablet-desktop responsive design
- **Accessible**: WCAG 2.1 AA compliance target
- **Performance**: Fast load times (<2 seconds for dashboards)

---

## HSBC Brand Guidelines

### Color Palette

```css
:root {
  /* Primary Colors */
  --hsbc-red: #DB0011;
  --hsbc-white: #FFFFFF;
  --hsbc-black: #1D1D1B;
  --hsbc-grey: #B1B3B3;

  /* Supporting Colors */
  --hsbc-light-grey: #F5F5F5;
  --hsbc-dark-grey: #666666;
  --hsbc-border-grey: #E0E0E0;

  /* Semantic Colors */
  --success-green: #28A745;
  --warning-orange: #FFA500;
  --danger-red: #DC3545;
  --info-blue: #17A2B8;
}
```

### Typography

**Font Stack:**
```css
font-family: 'Univers', Arial, sans-serif;
```

**Font Weights:**
- Regular: 400
- Bold: 700

**Type Scale:**
```css
--font-size-xs: 12px;
--font-size-sm: 14px;
--font-size-base: 16px;
--font-size-lg: 18px;
--font-size-xl: 24px;
--font-size-2xl: 32px;
--font-size-3xl: 48px;
```

### Spacing System

```css
--spacing-xs: 4px;
--spacing-sm: 8px;
--spacing-md: 16px;
--spacing-lg: 24px;
--spacing-xl: 32px;
--spacing-2xl: 48px;
```

### Component Styling

**Buttons:**
```css
.hsbc-btn-primary {
  background: var(--hsbc-red);
  color: var(--hsbc-white);
  border: none;
  border-radius: 3px;
  padding: 12px 24px;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
}

.hsbc-btn-primary:hover {
  background: #B00010; /* Darker red */
}

.hsbc-btn-secondary {
  background: var(--hsbc-white);
  color: var(--hsbc-black);
  border: 2px solid var(--hsbc-black);
  border-radius: 3px;
  padding: 12px 24px;
  font-size: 16px;
  font-weight: 700;
  cursor: pointer;
}
```

**Cards:**
```css
.hsbc-card {
  background: var(--hsbc-white);
  border: 1px solid var(--hsbc-border-grey);
  border-radius: 4px;
  padding: var(--spacing-lg);
  box-shadow: 0 2px 4px rgba(0,0,0,0.1);
}
```

**Hexagon Motif:**
- Use hexagonal shapes for icons, decorative elements
- Maintain hexagon in logo and brand elements
- Apply subtle hexagonal angles to card corners where appropriate

---

## Application Architecture

### Technology Stack

**Frontend Framework:**
- React 18.x with TypeScript 5.x
- React Router v6 for routing
- React Query (TanStack Query) for server state management
- Redux Toolkit for global UI state (if needed)

**UI Component Library:**
- Material-UI (MUI) v5 with HSBC theme customization
- OR Ant Design with HSBC theme

**Build Tools:**
- Vite for fast development and bundling
- ESLint + Prettier for code quality

**Testing:**
- Jest + React Testing Library for unit tests
- Cypress for E2E testing

### Folder Structure

```
src/
├── components/           # Reusable UI components
│   ├── common/          # Buttons, Cards, Modals, etc.
│   ├── layout/          # Header, Sidebar, Footer
│   └── forms/           # Form inputs, validation
├── modules/             # Feature modules
│   ├── auth/           # Login, logout, session
│   ├── documents/      # Document Inventory
│   ├── mandates/       # Mandate Onboarding
│   ├── kpi/            # KPI Dashboard
│   ├── reporting/      # Client Reporting
│   ├── fees/           # Fees & Billing
│   └── products/       # Product Lifecycles
├── hooks/              # Custom React hooks
├── services/           # API client services
├── utils/              # Utility functions
├── styles/             # Global styles, HSBC theme
├── types/              # TypeScript type definitions
└── App.tsx             # Root component
```

---

## Navigation & Layout

### Layout Structure

```
┌─────────────────────────────────────────────────────┐
│  HEADER (Fixed Top)                                 │
│  [Logo] [Navigation] [User Profile] [Logout]       │
├─────────────────────────────────────────────────────┤
│  SIDEBAR    │  MAIN CONTENT AREA                    │
│  (Fixed)    │                                       │
│             │                                       │
│  Menu       │  Page Content                         │
│  Items      │                                       │
│             │                                       │
│             │                                       │
│             │                                       │
└─────────────┴───────────────────────────────────────┘
```

### Header Component

**Elements:**
- **Logo**: HSBC hexagon logo (top left, 60px height)
- **Application Title**: "Client Portal" (next to logo, HSBC Black, 24px)
- **User Profile**: Avatar + "Super User" display name (top right)
- **Logout Button**: Red button (top right corner)

**Header Styling:**
```css
.header {
  background: var(--hsbc-white);
  border-bottom: 3px solid var(--hsbc-red);
  padding: 16px 24px;
  display: flex;
  justify-content: space-between;
  align-items: center;
}
```

### Sidebar Navigation

**Navigation Items:**

```
📁 Document Inventory
📊 Mandate Onboarding
📈 KPI Dashboard
📄 Client Reporting
💰 Fees & Billing
🚀 Product Lifecycles
⚙️ Settings
```

**Sidebar Styling:**
```css
.sidebar {
  width: 250px;
  background: var(--hsbc-light-grey);
  border-right: 1px solid var(--hsbc-border-grey);
  padding: var(--spacing-lg);
}

.sidebar-item {
  padding: 12px 16px;
  margin-bottom: 8px;
  border-radius: 4px;
  cursor: pointer;
  font-size: 16px;
  color: var(--hsbc-black);
}

.sidebar-item.active {
  background: var(--hsbc-red);
  color: var(--hsbc-white);
}

.sidebar-item:hover {
  background: var(--hsbc-grey);
}
```

**Responsive Behavior:**
- Desktop (>1024px): Fixed sidebar visible
- Tablet (768-1024px): Collapsible sidebar with hamburger menu
- Mobile (<768px): Hidden sidebar, full hamburger menu

---

## Module Specifications

### 1. Login & Authentication

**Page:** `/login`

**Layout:**
```
┌─────────────────────────────────────┐
│                                     │
│         [HSBC Logo]                 │
│                                     │
│    HSBC Client Portal               │
│                                     │
│    [Login with HSBC SSO Button]    │
│                                     │
│                                     │
└─────────────────────────────────────┘
```

**Components:**

1. **Login Container**
   - Centered vertically and horizontally
   - Max width: 400px
   - White card with subtle shadow

2. **HSBC Logo**
   - Hexagon logo, 120px width
   - Centered

3. **Title**
   - "HSBC Client Portal"
   - Font size: 32px
   - HSBC Black
   - Centered

4. **SSO Login Button**
   - Primary red button
   - Full width
   - Text: "Login with HSBC SSO"
   - Icon: Lock icon (left side)

**User Flow:**
1. User lands on `/login`
2. Clicks "Login with HSBC SSO"
3. Redirects to HSBC OpenAM (external)
4. After successful auth, returns to `/dashboard`
5. JWT token stored in localStorage/sessionStorage

**Component Code Structure:**
```tsx
// src/modules/auth/LoginPage.tsx
import React from 'react';
import { useNavigate } from 'react-router-dom';
import { Button, Box, Typography } from '@mui/material';
import LockIcon from '@mui/icons-material/Lock';

const LoginPage: React.FC = () => {
  const navigate = useNavigate();

  const handleLogin = () => {
    // Redirect to SSO endpoint
    window.location.href = '/api/auth/sso/login';
  };

  return (
    <Box className="login-container">
      <img src="/hsbc-logo.svg" alt="HSBC Logo" />
      <Typography variant="h3">HSBC Client Portal</Typography>
      <Button
        variant="contained"
        startIcon={<LockIcon />}
        onClick={handleLogin}
        className="hsbc-btn-primary"
      >
        Login with HSBC SSO
      </Button>
    </Box>
  );
};
```

---

### 2. Client Document Inventory

**Page:** `/documents`

**Purpose:** Secure repository for all client documents with search, upload, and version control.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  Client Document Inventory                          │
│  ─────────────────────────────────────────────      │
│                                                     │
│  [Search Box]  [Filter Dropdown]  [Upload Button]  │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Document Table                              │  │
│  │ ┌────┬──────────┬──────┬──────┬─────────┐  │  │
│  │ │ ID │ Name     │ Type │ Date │ Actions │  │  │
│  │ ├────┼──────────┼──────┼──────┼─────────┤  │  │
│  │ │ 1  │ Contract │ PDF  │ ... │ View... │  │  │
│  │ └────┴──────────┴──────┴──────┴─────────┘  │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Page Header**
   - Title: "Client Document Inventory"
   - Subtitle: "Secure repository for all client documents"

2. **Toolbar**
   - **Search Box**: Full-text search (left side, 300px width)
   - **Filter Dropdown**: Filter by document type (PDF, DOCX, XLSX, PPTX)
   - **Upload Button**: Primary red button (right side)

3. **Document Table**
   - **Columns:**
     - ID (50px)
     - Document Name (flexible width)
     - Client Name (150px)
     - Document Type (100px)
     - Upload Date (150px)
     - Version (80px)
     - Actions (120px)

   - **Actions:**
     - View (eye icon)
     - Download (download icon)
     - Version History (clock icon)
     - Delete (trash icon, red)

4. **Pagination**
   - 25 documents per page
   - Page numbers at bottom

**Component Code Structure:**
```tsx
// src/modules/documents/DocumentInventory.tsx
import React, { useState } from 'react';
import {
  Box,
  TextField,
  Button,
  Table,
  TableBody,
  TableCell,
  TableContainer,
  TableHead,
  TableRow,
  IconButton,
  Select,
  MenuItem
} from '@mui/material';
import {
  Visibility,
  Download,
  History,
  Delete,
  Upload
} from '@mui/icons-material';

const DocumentInventory: React.FC = () => {
  const [searchTerm, setSearchTerm] = useState('');
  const [filterType, setFilterType] = useState('all');

  return (
    <Box className="document-inventory">
      <Box className="toolbar">
        <TextField
          placeholder="Search documents..."
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
        />
        <Select value={filterType} onChange={(e) => setFilterType(e.target.value)}>
          <MenuItem value="all">All Types</MenuItem>
          <MenuItem value="pdf">PDF</MenuItem>
          <MenuItem value="docx">DOCX</MenuItem>
          <MenuItem value="xlsx">XLSX</MenuItem>
        </Select>
        <Button
          variant="contained"
          startIcon={<Upload />}
          className="hsbc-btn-primary"
        >
          Upload Document
        </Button>
      </Box>

      <TableContainer>
        <Table>
          <TableHead>
            <TableRow>
              <TableCell>ID</TableCell>
              <TableCell>Document Name</TableCell>
              <TableCell>Client</TableCell>
              <TableCell>Type</TableCell>
              <TableCell>Upload Date</TableCell>
              <TableCell>Version</TableCell>
              <TableCell>Actions</TableCell>
            </TableRow>
          </TableHead>
          <TableBody>
            {/* Map documents here */}
          </TableBody>
        </Table>
      </TableContainer>
    </Box>
  );
};
```

**Upload Modal:**
```
┌───────────────────────────────────┐
│  Upload Document                  │
│  ─────────────────────────────    │
│                                   │
│  [Drag & Drop Area]               │
│  or                               │
│  [Browse Files Button]            │
│                                   │
│  Document Type: [Dropdown]        │
│  Client: [Dropdown]               │
│  Tags: [Multi-select]             │
│                                   │
│  [Cancel] [Upload]                │
└───────────────────────────────────┘
```

---

### 3. Mandate Onboarding Dashboard

**Page:** `/mandates`

**Purpose:** Track mandate onboarding workflows with real-time status updates from Appian.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  Mandate Onboarding Dashboard                       │
│  ─────────────────────────────────────────────      │
│                                                     │
│  ┌────────┬────────┬────────┬────────┐            │
│  │Active  │Pending │Complete│Delayed │            │
│  │  45    │  12    │  230   │   3    │            │
│  └────────┴────────┴────────┴────────┘            │
│                                                     │
│  [View Toggle: Kanban | Gantt | Table]            │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Mandate List/Kanban/Gantt View             │  │
│  │                                             │  │
│  │  [Mandate Cards/Rows]                       │  │
│  │                                             │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Summary Cards (KPI Cards)**
   - **Active Mandates**: Count of in-progress mandates
   - **Pending Review**: Awaiting approval
   - **Completed**: Successfully onboarded
   - **Delayed**: Exceeding SLA (red indicator)

2. **View Toggle**
   - Three view modes:
     - **Kanban Board**: Drag-and-drop cards in columns
     - **Gantt Chart**: Timeline visualization
     - **Table View**: Traditional data table

3. **Kanban Board View** (Default)
   - **Columns:**
     - New Requests
     - Documentation Review
     - Compliance Check
     - Final Approval
     - Completed

   - **Card Content:**
     - Client name
     - Mandate ID
     - Start date
     - Days in progress
     - SLA indicator (green/yellow/red)
     - Assigned owner

4. **Table View**
   - **Columns:**
     - Mandate ID
     - Client Name
     - Status
     - Start Date
     - Expected Completion
     - Days Remaining
     - SLA Status
     - Actions (View Details)

**Component Code Structure:**
```tsx
// src/modules/mandates/MandateOnboarding.tsx
import React, { useState } from 'react';
import { Box, Card, Typography, ToggleButton, ToggleButtonGroup } from '@mui/material';
import { ViewKanban, Timeline, TableChart } from '@mui/icons-material';

type ViewMode = 'kanban' | 'gantt' | 'table';

const MandateOnboarding: React.FC = () => {
  const [viewMode, setViewMode] = useState<ViewMode>('kanban');

  return (
    <Box className="mandate-onboarding">
      <Typography variant="h4">Mandate Onboarding Dashboard</Typography>

      {/* Summary Cards */}
      <Box className="summary-cards">
        <Card className="kpi-card">
          <Typography variant="h5">45</Typography>
          <Typography>Active</Typography>
        </Card>
        <Card className="kpi-card">
          <Typography variant="h5">12</Typography>
          <Typography>Pending</Typography>
        </Card>
        <Card className="kpi-card">
          <Typography variant="h5">230</Typography>
          <Typography>Completed</Typography>
        </Card>
        <Card className="kpi-card delayed">
          <Typography variant="h5">3</Typography>
          <Typography>Delayed</Typography>
        </Card>
      </Box>

      {/* View Toggle */}
      <ToggleButtonGroup value={viewMode} exclusive onChange={(e, val) => setViewMode(val)}>
        <ToggleButton value="kanban">
          <ViewKanban /> Kanban
        </ToggleButton>
        <ToggleButton value="gantt">
          <Timeline /> Gantt
        </ToggleButton>
        <ToggleButton value="table">
          <TableChart /> Table
        </ToggleButton>
      </ToggleButtonGroup>

      {/* Conditional Rendering based on viewMode */}
      {viewMode === 'kanban' && <KanbanView />}
      {viewMode === 'gantt' && <GanttView />}
      {viewMode === 'table' && <TableView />}
    </Box>
  );
};
```

**Mandate Detail Modal:**
```
┌───────────────────────────────────────┐
│  Mandate Details - MND-2024-001       │
│  ────────────────────────────────     │
│                                       │
│  Client: HSBC Private Banking Asia    │
│  Status: Documentation Review         │
│  Started: 2025-09-15                  │
│  SLA: 30 days (12 days remaining)     │
│                                       │
│  ┌─────────────────────────────────┐ │
│  │ Workflow Timeline               │ │
│  │ ✅ New Request (Completed)      │ │
│  │ 🔄 Documentation Review (Current)│ │
│  │ ⏳ Compliance Check (Pending)   │ │
│  │ ⏳ Final Approval (Pending)     │ │
│  └─────────────────────────────────┘ │
│                                       │
│  [Close] [View in Appian]             │
└───────────────────────────────────────┘
```

---

### 4. KPI Management Dashboard

**Page:** `/kpi`

**Purpose:** Display portfolio performance metrics and KPIs with embedded Qlik Sense visualizations.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  KPI Management Dashboard                           │
│  ─────────────────────────────────────────────      │
│                                                     │
│  [Client Selector] [Date Range] [Export Button]    │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Performance Summary Cards                   │  │
│  │ ┌──────┬──────┬──────┬──────┬──────┐        │  │
│  │ │Return│Sharpe│Alpha │Beta  │Vol   │        │  │
│  │ │+12.5%│ 1.45 │+2.3% │ 0.92 │8.7%  │        │  │
│  │ └──────┴──────┴──────┴──────┴──────┘        │  │
│  └─────────────────────────────────────────────┘  │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Embedded Qlik Sense Dashboard               │  │
│  │                                             │  │
│  │  [Qlik Visualizations]                      │  │
│  │                                             │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Toolbar**
   - **Client Selector**: Dropdown to select client/mandate
   - **Date Range Picker**: YTD, 1Y, 3Y, 5Y, Custom
   - **Export Button**: Export to PDF/Excel

2. **Performance Summary Cards**
   - **Total Return**: Percentage with up/down indicator
   - **Sharpe Ratio**: Numerical value
   - **Alpha**: Percentage vs benchmark
   - **Beta**: Numerical value
   - **Volatility**: Annualized percentage
   - **Max Drawdown**: Percentage (red if high)
   - **Tracking Error**: Percentage
   - **Information Ratio**: Numerical value

3. **Qlik Sense Embedded Dashboard**
   - Full-width iframe embedding Qlik Sense
   - SSO passthrough authentication
   - Interactive charts and filters

**Component Code Structure:**
```tsx
// src/modules/kpi/KPIDashboard.tsx
import React, { useState } from 'react';
import { Box, Card, Typography, Select, Button, MenuItem } from '@mui/material';
import { Download, TrendingUp, TrendingDown } from '@mui/icons-material';
import { DateRangePicker } from '@mui/lab';

const KPIDashboard: React.FC = () => {
  const [selectedClient, setSelectedClient] = useState('');
  const [dateRange, setDateRange] = useState('YTD');

  const kpiData = {
    totalReturn: 12.5,
    sharpeRatio: 1.45,
    alpha: 2.3,
    beta: 0.92,
    volatility: 8.7,
    maxDrawdown: -5.2,
    trackingError: 3.1,
    informationRatio: 0.74
  };

  return (
    <Box className="kpi-dashboard">
      <Typography variant="h4">KPI Management Dashboard</Typography>

      <Box className="toolbar">
        <Select value={selectedClient} onChange={(e) => setSelectedClient(e.target.value)}>
          <MenuItem value="all">All Clients</MenuItem>
          {/* Client options */}
        </Select>

        <Select value={dateRange} onChange={(e) => setDateRange(e.target.value)}>
          <MenuItem value="YTD">YTD</MenuItem>
          <MenuItem value="1Y">1 Year</MenuItem>
          <MenuItem value="3Y">3 Years</MenuItem>
          <MenuItem value="5Y">5 Years</MenuItem>
        </Select>

        <Button startIcon={<Download />} className="hsbc-btn-secondary">
          Export
        </Button>
      </Box>

      {/* KPI Summary Cards */}
      <Box className="kpi-cards">
        <Card className="kpi-card">
          <Typography variant="body2">Total Return</Typography>
          <Typography variant="h4" className="positive">
            +{kpiData.totalReturn}% <TrendingUp />
          </Typography>
        </Card>
        {/* More KPI cards */}
      </Box>

      {/* Qlik Sense Embed */}
      <Box className="qlik-embed">
        <iframe
          src="/api/qlik/dashboard?auth=sso"
          width="100%"
          height="800px"
          frameBorder="0"
        />
      </Box>
    </Box>
  );
};
```

---

### 5. Client Reporting

**Page:** `/reporting`

**Purpose:** Generate, schedule, and distribute client reports.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  Client Reporting                                   │
│  ─────────────────────────────────────────────      │
│                                                     │
│  [Tab: Generate Report | Scheduled Reports | History]│
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Generate New Report                         │  │
│  │                                             │  │
│  │ Report Type: [Dropdown]                     │  │
│  │ Client: [Dropdown]                          │  │
│  │ Date Range: [Date Picker]                   │  │
│  │ Format: [PDF] [Excel] [PowerPoint]          │  │
│  │                                             │  │
│  │ [Generate Report Button]                    │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Tab Navigation**
   - **Generate Report**: Create ad-hoc reports
   - **Scheduled Reports**: View/manage scheduled reports
   - **Report History**: View past generated reports

2. **Generate Report Tab**
   - **Report Type Dropdown**:
     - Performance Report
     - Attribution Analysis
     - Risk Report
     - Compliance Report
     - Custom Report

   - **Client Selector**: Multi-select for multiple clients
   - **Date Range Picker**: Start and end dates
   - **Format Selection**: Radio buttons for PDF, Excel, PowerPoint
   - **Additional Options**:
     - Include benchmark comparison (checkbox)
     - Include commentary (checkbox)

   - **Generate Button**: Primary red button

3. **Scheduled Reports Tab**
   - Table of scheduled reports:
     - Report Name
     - Schedule (Monthly/Quarterly/Annual)
     - Next Run Date
     - Recipients
     - Actions (Edit, Delete, Run Now)

   - **New Schedule Button**: Create new scheduled report

4. **Report History Tab**
   - Table of past reports:
     - Report Name
     - Generated Date
     - Client
     - Format
     - Actions (Download, Share, Delete)

   - **Filters**: Date range, client, report type
   - **Pagination**

**Component Code Structure:**
```tsx
// src/modules/reporting/ClientReporting.tsx
import React, { useState } from 'react';
import {
  Box,
  Tabs,
  Tab,
  Card,
  Select,
  MenuItem,
  Button,
  FormControl,
  FormLabel,
  RadioGroup,
  Radio,
  FormControlLabel,
  Checkbox
} from '@mui/material';
import { Description } from '@mui/icons-material';

const ClientReporting: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [reportType, setReportType] = useState('');
  const [selectedClient, setSelectedClient] = useState('');
  const [format, setFormat] = useState('pdf');

  return (
    <Box className="client-reporting">
      <Typography variant="h4">Client Reporting</Typography>

      <Tabs value={activeTab} onChange={(e, val) => setActiveTab(val)}>
        <Tab label="Generate Report" />
        <Tab label="Scheduled Reports" />
        <Tab label="Report History" />
      </Tabs>

      {/* Tab 0: Generate Report */}
      {activeTab === 0 && (
        <Card className="generate-report-card">
          <FormControl fullWidth>
            <FormLabel>Report Type</FormLabel>
            <Select value={reportType} onChange={(e) => setReportType(e.target.value)}>
              <MenuItem value="performance">Performance Report</MenuItem>
              <MenuItem value="attribution">Attribution Analysis</MenuItem>
              <MenuItem value="risk">Risk Report</MenuItem>
              <MenuItem value="compliance">Compliance Report</MenuItem>
            </Select>
          </FormControl>

          <FormControl fullWidth>
            <FormLabel>Client</FormLabel>
            <Select value={selectedClient} onChange={(e) => setSelectedClient(e.target.value)}>
              {/* Client options */}
            </Select>
          </FormControl>

          <FormControl>
            <FormLabel>Format</FormLabel>
            <RadioGroup value={format} onChange={(e) => setFormat(e.target.value)}>
              <FormControlLabel value="pdf" control={<Radio />} label="PDF" />
              <FormControlLabel value="excel" control={<Radio />} label="Excel" />
              <FormControlLabel value="ppt" control={<Radio />} label="PowerPoint" />
            </RadioGroup>
          </FormControl>

          <Button
            variant="contained"
            startIcon={<Description />}
            className="hsbc-btn-primary"
          >
            Generate Report
          </Button>
        </Card>
      )}

      {/* Tab 1 & 2: Tables */}
    </Box>
  );
};
```

---

### 6. Fees & Billing (TBC)

**Page:** `/fees`

**Purpose:** Manage fee calculations, billing cycles, and invoice generation.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  Fees & Billing Management                          │
│  ─────────────────────────────────────────────      │
│                                                     │
│  [Tab: Fee Calculation | Invoices | Payment Tracking]│
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Fee Calculation                             │  │
│  │                                             │  │
│  │ Client: [Dropdown]                          │  │
│  │ Billing Period: [Date Range]                │  │
│  │                                             │  │
│  │ Fee Structure:                              │  │
│  │ • Management Fee: 0.50% of AUM              │  │
│  │ • Performance Fee: 20% above HWM            │  │
│  │                                             │  │
│  │ Calculated Fees:                            │  │
│  │ • Management Fee: HKD 125,000               │  │
│  │ • Performance Fee: HKD 45,000               │  │
│  │ • Total: HKD 170,000                        │  │
│  │                                             │  │
│  │ [Calculate] [Generate Invoice]              │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Tab Navigation**
   - **Fee Calculation**: Calculate fees for period
   - **Invoices**: View and manage invoices
   - **Payment Tracking**: Track payment status

2. **Fee Calculation Tab**
   - **Client Selector**: Dropdown
   - **Billing Period**: Start and end date
   - **Fee Structure Display**: Read-only display of fee rules
   - **Calculated Fees**:
     - Management Fee (calculated from AUM)
     - Performance Fee (calculated from returns above HWM)
     - Transaction Fees (if applicable)
     - Total
   - **Actions**:
     - Calculate Fees (button)
     - Generate Invoice (button)

3. **Invoices Tab**
   - Table of invoices:
     - Invoice Number
     - Client
     - Billing Period
     - Amount
     - Status (Draft, Pending Approval, Approved, Sent)
     - Actions (View, Edit, Send, Delete)

   - **New Invoice Button**

4. **Payment Tracking Tab**
   - Table of payments:
     - Invoice Number
     - Client
     - Amount
     - Due Date
     - Payment Status (Pending, Paid, Overdue)
     - Payment Date
     - Actions (Mark as Paid, Send Reminder)

**Component Code Structure:**
```tsx
// src/modules/fees/FeesAndBilling.tsx
import React, { useState } from 'react';
import { Box, Tabs, Tab, Card, Typography, Button } from '@mui/material';
import { Calculate, Receipt } from '@mui/icons-material';

const FeesAndBilling: React.FC = () => {
  const [activeTab, setActiveTab] = useState(0);
  const [calculatedFees, setCalculatedFees] = useState(null);

  const handleCalculate = () => {
    // API call to calculate fees
  };

  return (
    <Box className="fees-billing">
      <Typography variant="h4">Fees & Billing Management</Typography>

      <Tabs value={activeTab} onChange={(e, val) => setActiveTab(val)}>
        <Tab label="Fee Calculation" />
        <Tab label="Invoices" />
        <Tab label="Payment Tracking" />
      </Tabs>

      {activeTab === 0 && (
        <Card className="fee-calculation-card">
          {/* Fee calculation form */}

          {calculatedFees && (
            <Box className="fee-summary">
              <Typography>Management Fee: HKD {calculatedFees.managementFee}</Typography>
              <Typography>Performance Fee: HKD {calculatedFees.performanceFee}</Typography>
              <Typography variant="h6">Total: HKD {calculatedFees.total}</Typography>
            </Box>
          )}

          <Box className="actions">
            <Button
              startIcon={<Calculate />}
              onClick={handleCalculate}
              className="hsbc-btn-secondary"
            >
              Calculate Fees
            </Button>
            <Button
              startIcon={<Receipt />}
              disabled={!calculatedFees}
              className="hsbc-btn-primary"
            >
              Generate Invoice
            </Button>
          </Box>
        </Card>
      )}
    </Box>
  );
};
```

---

### 7. Product Development Lifecycles (TBC)

**Page:** `/products`

**Purpose:** Track investment product development from ideation to launch.

**Layout:**
```
┌─────────────────────────────────────────────────────┐
│  Product Development Lifecycles                     │
│  ─────────────────────────────────────────────      │
│                                                     │
│  [New Product] [Filter: All | Active | Archived]   │
│                                                     │
│  ┌─────────────────────────────────────────────┐  │
│  │ Product Pipeline (Kanban)                   │  │
│  │                                             │  │
│  │ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐ ┌─────┐   │  │
│  │ │Idea │ │Dev  │ │Reg  │ │Test │ │Live │   │  │
│  │ └─────┘ └─────┘ └─────┘ └─────┘ └─────┘   │  │
│  │   [Cards for each stage]                   │  │
│  └─────────────────────────────────────────────┘  │
└─────────────────────────────────────────────────────┘
```

**Components:**

1. **Toolbar**
   - **New Product Button**: Create new product
   - **Filter Dropdown**: All, Active, Archived

2. **Kanban Board**
   - **Stages:**
     - Ideation
     - Development
     - Regulatory Approval
     - Testing
     - Launch
     - Active

   - **Product Card**:
     - Product name
     - Product type
     - Stage
     - Key milestones
     - Assigned owner
     - Status indicator

3. **Product Detail View**
   - Product information
   - Milestones timeline
   - Regulatory checklist
   - Documents
   - Comments/notes
   - Status updates

**Component Code Structure:**
```tsx
// src/modules/products/ProductLifecycles.tsx
import React, { useState } from 'react';
import { Box, Button, Select, MenuItem, Card } from '@mui/material';
import { Add } from '@mui/icons-material';

const ProductLifecycles: React.FC = () => {
  const [filter, setFilter] = useState('all');

  const stages = ['Ideation', 'Development', 'Regulatory', 'Testing', 'Launch', 'Active'];

  return (
    <Box className="product-lifecycles">
      <Typography variant="h4">Product Development Lifecycles</Typography>

      <Box className="toolbar">
        <Button
          startIcon={<Add />}
          className="hsbc-btn-primary"
        >
          New Product
        </Button>

        <Select value={filter} onChange={(e) => setFilter(e.target.value)}>
          <MenuItem value="all">All Products</MenuItem>
          <MenuItem value="active">Active</MenuItem>
          <MenuItem value="archived">Archived</MenuItem>
        </Select>
      </Box>

      <Box className="kanban-board">
        {stages.map(stage => (
          <Box key={stage} className="kanban-column">
            <Typography variant="h6">{stage}</Typography>
            {/* Product cards */}
          </Box>
        ))}
      </Box>
    </Box>
  );
};
```

---

## Component Library

### Reusable Components

#### 1. HSBCButton

```tsx
// src/components/common/HSBCButton.tsx
import React from 'react';
import { Button, ButtonProps } from '@mui/material';
import './HSBCButton.css';

interface HSBCButtonProps extends ButtonProps {
  variant?: 'primary' | 'secondary' | 'danger';
}

export const HSBCButton: React.FC<HSBCButtonProps> = ({
  variant = 'primary',
  children,
  ...props
}) => {
  return (
    <Button
      className={`hsbc-btn hsbc-btn-${variant}`}
      {...props}
    >
      {children}
    </Button>
  );
};
```

#### 2. HSBCCard

```tsx
// src/components/common/HSBCCard.tsx
import React from 'react';
import { Card, CardContent, CardProps } from '@mui/material';
import './HSBCCard.css';

export const HSBCCard: React.FC<CardProps> = ({ children, ...props }) => {
  return (
    <Card className="hsbc-card" {...props}>
      <CardContent>
        {children}
      </CardContent>
    </Card>
  );
};
```

#### 3. PageHeader

```tsx
// src/components/layout/PageHeader.tsx
import React from 'react';
import { Box, Typography, Breadcrumbs, Link } from '@mui/material';

interface PageHeaderProps {
  title: string;
  subtitle?: string;
  breadcrumbs?: { label: string; href: string }[];
  actions?: React.ReactNode;
}

export const PageHeader: React.FC<PageHeaderProps> = ({
  title,
  subtitle,
  breadcrumbs,
  actions
}) => {
  return (
    <Box className="page-header">
      {breadcrumbs && (
        <Breadcrumbs>
          {breadcrumbs.map(crumb => (
            <Link key={crumb.href} href={crumb.href}>
              {crumb.label}
            </Link>
          ))}
        </Breadcrumbs>
      )}

      <Box className="header-content">
        <Box>
          <Typography variant="h3">{title}</Typography>
          {subtitle && <Typography variant="subtitle1">{subtitle}</Typography>}
        </Box>
        {actions && <Box className="header-actions">{actions}</Box>}
      </Box>
    </Box>
  );
};
```

#### 4. LoadingSpinner

```tsx
// src/components/common/LoadingSpinner.tsx
import React from 'react';
import { Box, CircularProgress } from '@mui/material';

export const LoadingSpinner: React.FC = () => {
  return (
    <Box className="loading-spinner">
      <CircularProgress style={{ color: 'var(--hsbc-red)' }} />
    </Box>
  );
};
```

#### 5. ErrorBoundary

```tsx
// src/components/common/ErrorBoundary.tsx
import React, { Component, ErrorInfo, ReactNode } from 'react';
import { Box, Typography, Button } from '@mui/material';

interface Props {
  children: ReactNode;
}

interface State {
  hasError: boolean;
  error?: Error;
}

export class ErrorBoundary extends Component<Props, State> {
  public state: State = { hasError: false };

  public static getDerivedStateFromError(error: Error): State {
    return { hasError: true, error };
  }

  public componentDidCatch(error: Error, errorInfo: ErrorInfo) {
    console.error('Uncaught error:', error, errorInfo);
  }

  public render() {
    if (this.state.hasError) {
      return (
        <Box className="error-boundary">
          <Typography variant="h4">Something went wrong</Typography>
          <Typography>{this.state.error?.message}</Typography>
          <Button onClick={() => window.location.reload()}>
            Reload Page
          </Button>
        </Box>
      );
    }

    return this.props.children;
  }
}
```

---

## Data & API Integration

### API Client Setup

```tsx
// src/services/api.ts
import axios from 'axios';

const API_BASE_URL = process.env.REACT_APP_API_URL || '/api';

export const apiClient = axios.create({
  baseURL: API_BASE_URL,
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Request interceptor for auth token
apiClient.interceptors.request.use(
  (config) => {
    const token = localStorage.getItem('jwt_token');
    if (token) {
      config.headers.Authorization = `Bearer ${token}`;
    }
    return config;
  },
  (error) => Promise.reject(error)
);

// Response interceptor for error handling
apiClient.interceptors.response.use(
  (response) => response,
  (error) => {
    if (error.response?.status === 401) {
      // Redirect to login
      window.location.href = '/login';
    }
    return Promise.reject(error);
  }
);
```

### API Service Examples

```tsx
// src/services/documentService.ts
import { apiClient } from './api';

export interface Document {
  id: string;
  name: string;
  clientName: string;
  type: string;
  uploadDate: string;
  version: string;
}

export const documentService = {
  getDocuments: async (params?: {
    search?: string;
    type?: string;
    page?: number;
    limit?: number;
  }): Promise<{ data: Document[]; total: number }> => {
    const response = await apiClient.get('/documents', { params });
    return response.data;
  },

  uploadDocument: async (file: File, metadata: {
    clientId: string;
    type: string;
    tags?: string[];
  }): Promise<Document> => {
    const formData = new FormData();
    formData.append('file', file);
    formData.append('metadata', JSON.stringify(metadata));

    const response = await apiClient.post('/documents/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    });
    return response.data;
  },

  downloadDocument: async (id: string): Promise<Blob> => {
    const response = await apiClient.get(`/documents/${id}/download`, {
      responseType: 'blob'
    });
    return response.data;
  },

  deleteDocument: async (id: string): Promise<void> => {
    await apiClient.delete(`/documents/${id}`);
  },
};
```

### React Query Setup

```tsx
// src/hooks/useDocuments.ts
import { useQuery, useMutation, useQueryClient } from '@tanstack/react-query';
import { documentService } from '../services/documentService';

export const useDocuments = (params?: {
  search?: string;
  type?: string;
  page?: number;
}) => {
  return useQuery({
    queryKey: ['documents', params],
    queryFn: () => documentService.getDocuments(params),
    staleTime: 5 * 60 * 1000, // 5 minutes
  });
};

export const useUploadDocument = () => {
  const queryClient = useQueryClient();

  return useMutation({
    mutationFn: ({ file, metadata }: { file: File; metadata: any }) =>
      documentService.uploadDocument(file, metadata),
    onSuccess: () => {
      // Invalidate documents query to refetch
      queryClient.invalidateQueries({ queryKey: ['documents'] });
    },
  });
};
```

---

## Technical Requirements

### Performance Targets

- **Initial Load Time**: < 2 seconds
- **Page Transition**: < 500ms
- **API Response Handling**: Loading states for all async operations
- **Table Pagination**: 25 items per page default
- **Image Optimization**: Lazy loading for images and charts

### Browser Support

- Chrome (latest 2 versions)
- Edge (latest 2 versions)
- Safari (latest 2 versions)
- **No IE11 support**

### Responsive Breakpoints

```css
/* Mobile */
@media (max-width: 767px) {
  /* Stack components vertically */
}

/* Tablet */
@media (min-width: 768px) and (max-width: 1023px) {
  /* Collapsible sidebar */
}

/* Desktop */
@media (min-width: 1024px) {
  /* Full layout with fixed sidebar */
}
```

### Accessibility (WCAG 2.1 AA)

- **Color Contrast**: Minimum 4.5:1 for text
- **Keyboard Navigation**: All interactive elements accessible via keyboard
- **Screen Reader Support**: Proper ARIA labels and roles
- **Focus Indicators**: Visible focus states (2px outline)
- **Form Labels**: All form inputs have associated labels
- **Error Messages**: Clear, descriptive error messages

### Security

- **Authentication**: JWT tokens stored in httpOnly cookies (preferred) or localStorage
- **Authorization**: API calls include Bearer token in Authorization header
- **CSRF Protection**: CSRF tokens for state-changing operations
- **XSS Prevention**: Sanitize user inputs, use React's built-in XSS protection
- **Content Security Policy**: CSP headers configured
- **Secrets**: No API keys or secrets in frontend code

### Error Handling

```tsx
// Global error handling pattern
try {
  const result = await apiCall();
  // Handle success
} catch (error) {
  if (error.response?.status === 404) {
    // Show not found message
  } else if (error.response?.status === 500) {
    // Show server error message
  } else {
    // Show generic error message
  }

  // Log error for debugging
  console.error('API Error:', error);
}
```

### Loading States

```tsx
// Loading state pattern
const { data, isLoading, error } = useDocuments();

if (isLoading) return <LoadingSpinner />;
if (error) return <ErrorMessage error={error} />;
if (!data) return null;

return <DocumentTable documents={data} />;
```

---

## Development Guidelines

### Code Style

- **TypeScript**: Strict mode enabled
- **Naming Conventions**:
  - Components: PascalCase (e.g., `DocumentInventory`)
  - Functions: camelCase (e.g., `handleUpload`)
  - Constants: UPPER_SNAKE_CASE (e.g., `API_BASE_URL`)
- **File Structure**: One component per file
- **Imports**: Group imports (React, third-party, local)

### State Management Strategy

- **Server State**: React Query (TanStack Query)
- **Global UI State**: Redux Toolkit (if needed)
- **Local Component State**: useState, useReducer
- **Form State**: React Hook Form

### Testing Strategy

- **Unit Tests**: All utility functions and hooks
- **Component Tests**: Critical user interactions
- **Integration Tests**: Key user flows (login, upload, report generation)
- **E2E Tests**: Happy path for each module

---

## Next Steps

### Phase 1: Core Setup (Week 1-2)
1. ✅ Set up React + TypeScript + Vite project
2. ✅ Configure HSBC theme with MUI
3. ✅ Implement authentication flow (SSO integration)
4. ✅ Build layout components (Header, Sidebar, Page)

### Phase 2: MVP Modules (Week 3-8)
1. ✅ **Document Inventory** (Week 3-4)
2. ✅ **Mandate Onboarding Dashboard** (Week 5)
3. ✅ **KPI Management Dashboard** (Week 6)
4. ✅ **Client Reporting** (Week 7-8)

### Phase 3: Additional Modules (Week 9-12)
1. 🔄 **Fees & Billing** (Week 9-10)
2. 🔄 **Product Lifecycles** (Week 11-12)
3. ✅ **Testing & Bug Fixes** (Week 12)

### Phase 4: Polish & Launch (Week 13-16)
1. ✅ Performance optimization
2. ✅ Accessibility audit
3. ✅ Security review
4. ✅ UAT preparation
5. ✅ Production deployment

---

## Appendix

### API Endpoint Reference

```
Authentication:
- POST   /api/auth/sso/login
- POST   /api/auth/sso/callback
- GET    /api/auth/me
- POST   /api/auth/logout

Documents:
- GET    /api/documents
- POST   /api/documents/upload
- GET    /api/documents/:id
- GET    /api/documents/:id/download
- DELETE /api/documents/:id
- GET    /api/documents/:id/versions

Mandates:
- GET    /api/mandates
- GET    /api/mandates/:id
- GET    /api/mandates/stats

KPI:
- GET    /api/kpi/performance
- GET    /api/kpi/performance/:mandateId
- GET    /api/qlik/dashboard

Reporting:
- POST   /api/reports/generate
- GET    /api/reports/scheduled
- GET    /api/reports/history
- POST   /api/reports/schedule

Fees:
- POST   /api/fees/calculate
- POST   /api/invoices
- GET    /api/invoices
- GET    /api/payments

Products:
- GET    /api/products
- POST   /api/products
- PUT    /api/products/:id
- GET    /api/products/:id/milestones
```

### Color Reference

| Color Name | Hex | Usage |
|------------|-----|-------|
| HSBC Red | #DB0011 | Primary actions, active states, highlights |
| HSBC White | #FFFFFF | Backgrounds, cards |
| HSBC Black | #1D1D1B | Text, icons |
| HSBC Grey | #B1B3B3 | Borders, inactive states |
| Success Green | #28A745 | Success messages, positive indicators |
| Warning Orange | #FFA500 | Warning messages, alerts |
| Danger Red | #DC3545 | Error messages, delete actions |
| Info Blue | #17A2B8 | Info messages, links |

---

**End of Frontend PRD**

*This document is ready for AI-assisted code generation. Start with the core setup and authentication, then build modules incrementally.*
