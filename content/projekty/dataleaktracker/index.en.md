+++
title = "DataLeakTracker"
seo_title = "DataLeakTracker data breach registry"
url = "/en/projects/dataleaktracker/"
description = "An independent public registry of data breaches and exposures with source references, verification history and an API for incident metadata."
date = 2026-10-05T19:10:00+02:00
lastmod = 2026-12-12
homepage = "https://dataleaktracker.org/"
logo = "/images/projects/dataleaktracker.svg"
logo_alt = "DataLeakTracker logo"
github = "https://github.com/labudzinski/dataleaktracker.org"
technologies = ["OSINT", "Security", "Data breaches"]
+++

I built DataLeakTracker to make it easier to follow a data breach as new information emerges. The registry brings together organizational statements, public records and media reports. It is in public beta.

## What an incident record contains

Each record has a permanent identifier, a timeline, links to sources and a verification history. It identifies the organizations involved and the types of data described in the sources. The record distinguishes confirmed facts from estimates and unverified claims. Its verification status concerns the information reported and does not determine legal liability.

You can filter records by country, sector, verification status and risk level. The registry also includes organization profiles and statistics. The interface is available in English, Polish, German and Czech. You can submit a source or correction without providing contact details.

## Using the data

The public API and CSV export provide metadata for published incidents. Analysts can use it for context or map the fields into a SIEM. This is a research resource, not a live alert feed. The registry does not publish stolen databases, passwords or credentials.
