+++
title = "About me"
url = "/en/about/"
description = "I’m Dominik Labudzinski, a software architect, CTO and CSO at BrandOriented. I design highly available systems and develop libraries in Go and PHP."
tagline = "Dominik Labudzinski"
career_start = 2002
role = "Software architect · CTO and CSO at BrandOriented"
technologies = ["PHP", "Java", "Go", "Python", "Swift", "C#", "JavaScript", "SQL", "PostgreSQL", "MySQL", "Docker", "Kubernetes"]
date = 2026-12-12
+++

I taught myself to program and started writing software professionally in 2002. What I’m responsible for has changed over the years. Writing code is still one of the parts of the job I enjoy most.

I joined **BrandOriented** in 2016 as a developer working on applications, infrastructure and deployments. Since 2018 I’ve combined my work as a software architect with the roles of CTO and CSO.

One advantage of spending a decade at the same company is getting to revisit my own design decisions. Sometimes I’m the engineer who has to extend a system I designed years earlier.

## Architecture and operations

I design highly available systems. To understand how a failure affects a business, I follow a single operation through the services it depends on.

Take an online order. If the store needs an immediate stock reservation, an outage in the warehouse system can stop sales even when every application server is healthy. I work with the team to establish whether orders can wait for a reservation and what the store can promise customers in the meantime.

## Libraries and applications

I’ve run **Lemric** since 2022. I develop a range of Go and PHP libraries, only some of which are public.

In [Event Dispatcher for Go](/en/projects/eventdispatcher-go/), the dispatcher takes a snapshot of the handlers for an event and releases the lock before invoking them. This allows other goroutines to register handlers while the current ones are running.

[BatchRequest](/en/projects/batch-request/) lets PHP applications handle multiple API calls in one HTTP request. Each operation has its own result. I also built a Symfony Profiler panel that shows the duration and status code of each call.

## Tracking data breaches

I run [DataLeakTracker](/en/projects/dataleaktracker/), a public registry of data exposure incidents. I compare organizational statements, public records and media reports to reconstruct the timeline. Each entry distinguishes confirmed facts from estimates and unverified claims, with sources and a record of changes.

## Training and certificates

In March 2026 I completed two Google courses, *Play It Safe: Manage Security Risks* and *Connect and Protect: Networks and Network Security*. The course certificates and my other credentials are on [LinkedIn](https://www.linkedin.com/in/dominik-l/).

## Outside work

I built [LemricFit](/en/projects/lemricfit/) for my own workouts. I wanted to record routes and training sessions on my phone without creating an account or uploading them to the cloud.

I also run Wydawnictwo Lemric and wrote the Polish book *Detektywi z Wi-Fi: Tajemnice cyfrowego świata*.
