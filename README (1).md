# Software Quality Engineering (SQE) Lab Manual

**Munesh Kumar** · **BSE-24F-010**  
BS Software Engineering, 5th Semester  
Department of Computer Science, Sindh Madressatul Islam University  
**Lab Instructor** Hassan Raza

## Overview

This repository contains my work for all 12 SQE labs. The first eight labs cover browser automation with Python and Selenium WebDriver. The final four focus on choosing test inputs, reporting defects, checking requirement coverage, and exploring a search feature.

## Lab guide

The page numbers refer to the original merged manual.

| Lab | Topic | Description | Pages |
| --- | --- | --- | --- |
| 01 | Launch Browser & Navigate URLs | Start Chrome with WebDriver, open URLs, check page titles, and navigate between pages. | 4–17 |
| 02 | Locating Web Elements | Find elements using IDs, names, link text, CSS selectors, and XPath. Compare which locators identify the intended element. | 18–27 |
| 03 | Interacting with Form Elements | Enter and clear text, click form controls, and select options from dropdown menus. | 28–34 |
| 04 | Handling Alerts & Pop-ups | Read JavaScript alerts, accept or dismiss confirmation dialogs, and enter text into prompts. | 35–40 |
| 05 | Waiting Mechanisms (Basic) | Compare implicit and explicit waits when elements take time to appear or become available for interaction. | 41–44 |
| 06 | Taking Screenshots | Save screenshots of the browser window and individual elements to document test results. | 45–50 |
| 07 | Form Validation using Selenium | Submit empty required fields and incorrectly formatted email addresses, then inspect the browser’s validation messages. | 51–56 |
| 08 | Test Case Design for Login Page | Design positive, negative, and edge cases for login. Automate the checks with Selenium and Python’s unittest framework. | 57–64 |
| 09 | Equivalence Partitioning & Boundary Value Analysis | Group inputs into valid and invalid classes. Choose representative values and test inputs just below, at, and above each limit. | 65–68 |
| 10 | Bug Report Writing | Document steps to reproduce a defect, expected and actual results, and supporting evidence. Distinguish the impact of a bug from the urgency of fixing it. | 69–71 |
| 11 | Requirement Traceability Matrix (RTM) | Map requirements to test cases and trace each test back to its requirement to identify gaps in coverage. | 72–74 |
| 12 | Exploratory Testing on a Search Feature | Define a testing goal, explore search behavior in a timed session, and record observations, defects, and follow-up questions. | 75–80 |

## Tools and techniques

- **Python 3, Selenium WebDriver, and Google Chrome** for browser automation
- **unittest** for organizing automated tests and checking expected results
- **Manual testing** for test design, defect reporting, requirements coverage, and exploratory sessions
