+++
title = "System integration and APIs"
url = "/en/services/system-integration/"
weight = 50
date = 2026-12-12
area = "build"
description = "Connect e-commerce, warehouse and accounting systems. Define who owns each update, how retries work and how to reconcile data after an outage."
lead = "The store says an order is waiting to ship. The warehouse has already sent it. If someone has to call around to find out which system is right, I can help."
results = ["Data ownership and exchange rules", "API integration", "Recovery and reconciliation procedures"]
cta = "Plan your integration"
prompt = "List the systems you want to connect and one piece of information people currently retype or check by hand."
+++

## One order, two shipments

A warehouse accepts an order, but the connection drops before it confirms receipt. When the store tries again, how does the warehouse recognize the same shipment?

I define how both sides identify each operation and where to check its outcome. That gives the integration a way to recover after an interruption without issuing a second shipping instruction.

## Who can change the delivery address?

Once a label has been printed, changing the address on the customer’s account may have no effect. I work with sales and logistics to establish the last point at which each side can make a change. Then I implement the agreed rules and a way to identify missing confirmations.

## Test the recovery path

We run the workflow through a disconnection and a synchronization restart. We check that both systems agree and that staff can reconstruct what happened to one order. My [BatchRequest library](/en/projects/batch-request/) illustrates how I handle individual results within a single HTTP request.
