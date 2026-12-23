# SIH 2026 Problem Statements Dataset

## Overview
This dataset contains the official problem statements for the **Smart India Hackathon (SIH) 2026**. It provides detailed information on various challenges posed by different organizations, ministries, and state governments for participants to solve.

## Dataset Statistics
- **Total Problem Statements (Records):** 226
- **Participating Organizations:** 30
- **Categories:** 2 (Software, Hardware)
- **Themes:** 18
- **Submitted Ideas:** The dataset captures the state before any ideas were submitted ('0/500' for all problem statements).

## Data Visualizations

### 1. Problem Statements by Category
![Problem Statements by Category](ps_by_category.png)

### 2. Top 10 Organizations by Problem Statements
![Top 10 Organizations](ps_by_organization.png)

### 3. Problem Statements by Theme
![Problem Statements by Theme](ps_by_theme.png)

## Column Descriptions
- **S.No.**: Serial Number.
- **Organization**: The organization, ministry, or department providing the problem statement.
- **Problem Statement Title**: The title of the problem statement.
- **Category**: The category of the problem (e.g., Software, Hardware).
- **PS Number**: The unique identifier for the problem statement.
- **Submitted Idea(s) Count**: The number of ideas submitted for the problem statement (formatted as `<current>/<limit>`).
- **Theme**: The primary theme or domain the problem belongs to.
- **Deadline for Idea Submission**: The final date for participants to submit their ideas.

## Data Cleaning Information
To prepare this dataset for publication, the following basic cleaning steps were performed while preserving all original records:
- **Whitespace Formatting**: Removed leading and trailing spaces, and consolidated multiple internal spaces into a single space across all text columns.
- **Deduplication**: Verified that all 226 records are unique based on their PS Numbers.
- **Format Standardisation**: Exported to UTF-8 CSV and a formatted Excel file with readable widths, bolded headers, and auto-filters. No new derived columns were added to preserve the original structure.

## Data Source

This dataset was compiled from problem statements published on the **official Smart India Hackathon (SIH) 2026 portal**.

The dataset has been collected and organized for educational, research, analytical, and hackathon-related purposes. The original problem statement information has been preserved while performing basic formatting and data-cleaning operations for dataset usability.

**Source:** Official Smart India Hackathon (SIH) 2026 Portal
