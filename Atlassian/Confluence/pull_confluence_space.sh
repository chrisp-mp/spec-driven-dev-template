#!/bin/bash
# Confluence Space Pull Script
# Systematically pulls all pages from HSBCHKCP space using MCP Confluence tools

set -e

SPACE_KEY="HSBCHKCP"
BASE_DIR="./HSBCHKCP"

echo "=================================================="
echo "Confluence Space Sync: $SPACE_KEY"
echo "=================================================="

# Create base directory structure
mkdir -p "$BASE_DIR"
mkdir -p "$BASE_DIR/business-requirements"
mkdir -p "$BASE_DIR/technical-requirements"
mkdir -p "$BASE_DIR/templates"

echo "✓ Directory structure created"

# Page IDs discovered from search
# Homepage and top-level pages
HOMEPAGE_ID="4587822"
EXEC_SUMMARY_ID="4554757"
STAKEHOLDERS_ID="4554774"
PROBLEM_STATEMENT_ID="4685838"
SUCCESS_METRICS_ID="4685856"
CONSTRAINTS_ID="4522326"
RISKS_ID="4587882"
OUT_OF_SCOPE_ID="4554829"

# Folder pages
BIZ_REQ_FOLDER_ID="5210132"
TECH_REQ_FOLDER_ID="5308451"
TEMPLATES_FOLDER_ID="5373980"

# Requirements pages
REQUIREMENTS_ID="4554793"
FUNC_REQ_ID="4522309"
NON_FUNC_REQ_ID="4554811"
USER_PERSONAS_ID="4522344"
USE_CASES_ID="4685874"

# Template pages
TEMPLATE_PROJECT_ID="4587838"
TEMPLATE_DECISION_ID="4587850"
TEMPLATE_MEETING_ID="4587862"

echo ""
echo "Page IDs to fetch: 18 pages"
echo ""
echo "Note: Use MCP Confluence tools to fetch each page"
echo "Example: mcp__MCP_DOCKER__confluence_get_page with page_id and convert_to_markdown=true"
echo ""
echo "Pages will be saved with frontmatter including:"
echo "  - confluence_page_id"
echo "  - confluence_url"
echo "  - space_key"
echo "  - version"
echo "  - last_synced"
echo ""
echo "Directory structure:"
echo "$BASE_DIR/"
echo "├── README.md (homepage)"
echo "├── executive-summary.md"
echo "├── stakeholders.md"
echo "├── problem-statement.md"
echo "├── success-metrics.md"
echo "├── constraints-and-assumptions.md"
echo "├── risks-and-mitigation.md"
echo "├── out-of-scope.md"
echo "├── business-requirements/"
echo "│   ├── README.md (folder page)"
echo "│   ├── requirements.md"
echo "│   ├── functional-requirements.md"
echo "│   ├── non-functional-requirements.md"
echo "│   ├── user-personas.md"
echo "│   └── use-cases.md"
echo "├── technical-requirements/"
echo "│   └── README.md (folder page)"
echo "└── templates/"
echo "    ├── README.md (folder page)"
echo "    ├── template-project-plan.md"
echo "    ├── template-decision-documentation.md"
echo "    └── template-meeting-notes.md"
echo ""
echo "Ready to pull pages using Claude with MCP tools."
