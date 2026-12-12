+++
title = "Event Dispatcher for Go"
seo_title = "Event Dispatcher for Go — API and usage"
url = "/en/projects/eventdispatcher-go/"
description = "A Go library for dispatching named events to listeners, with priorities, subscribers, concurrent registration and a read-only dispatcher."
date = 2026-07-08T12:00:00+02:00
lastmod = 2026-12-12
docs_url = "https://docs.lemric.com/eventdispatcher-go/"
go_module = "github.com/lemric/eventdispatcher-go"
license = "Proprietary"
technologies = ["Go", "Events", "Concurrency"]
+++

Event Dispatcher for Go implements the observer pattern. Each event has a name, such as `user.created` or `order.placed`. Listeners receive an instance of the `Event` interface.

## Registration and dispatch

Register a listener with `AddListener`. Higher priorities run first. The returned function removes that registration by ID. You can also use `RemoveListener` with a function pointer. Subscribers group handlers for several events through `SubscribedEvents()`, `AddSubscriber` and `RemoveSubscriber`.

The dispatcher uses `sync.Map` and per-event locks. It takes a snapshot of the listener list and releases the lock before invoking any handlers. It recovers from listener panics so one failure needn’t interrupt the entire dispatch.

## Event types

A custom type implements `EventName()`. Pass an empty name to dispatch using that method. Embed `BaseEvent` if a listener needs to stop propagation with `StopPropagation()`.

For dynamic payloads, the library pools `GenericEvent` instances with `AcquireGenericEvent()` and `ReleaseGenericEvent()`. The `ImmutableEventDispatcher` proxy allows dispatch but panics on attempts to change registrations. The documentation includes the full API, examples and tests.
