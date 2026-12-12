+++
title = "Database design and SQL performance"
url = "/en/services/database-performance/"
weight = 30
date = 2026-12-12
area = "improve"
description = "Find out why your application slows down under load. I examine query plans, indexes and locks, then measure how changes affect reads and writes."
lead = "Does saving an order take longer whenever accounting runs a report? Before you pay for a bigger server, I’ll trace where the time goes."
results = ["Bottleneck analysis", "SQL or application changes", "Before and after measurements"]
cta = "Discuss a performance issue"
prompt = "Tell me which database you use, what slows down and when it happens. An approximate wait time is enough to start."
+++

## A slow report can be made of fast queries

The database’s slow query log may look fine. Yet if an application loads a list of invoices and makes another query for each invoice’s line items, wait time grows with the number of invoices.

I trace the operation from the click to the finished report. I count database calls, examine execution plans and check where transactions wait for locks.

## Test the fix under comparable load

An index that speeds up a monthly report can add work to every order your store writes. I measure both operations and compare results under similar conditions. You’ll see what to change in SQL, what belongs in the application and what can wait.

## Starting with a new schema?

I also design databases from scratch. We identify which rules must hold when two users update the same record concurrently. If you’re replacing a live database, I can help [plan the migration and verify the data](/en/services/system-modernization/).
