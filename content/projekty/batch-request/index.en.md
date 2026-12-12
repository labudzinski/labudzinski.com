+++
title = "BatchRequest"
seo_title = "BatchRequest for Symfony and Laravel"
url = "/en/projects/batch-request/"
description = "A PHP library for Symfony and Laravel that handles multiple API calls in one HTTP request and reports each result separately."
date = 2026-07-08T00:00:00+02:00
lastmod = 2026-12-12
github = "https://github.com/Lemric/BatchRequest"
composer = "lemric/batch-request"
license = "MIT"
license_url = "https://github.com/Lemric/BatchRequest/blob/main/LICENSE"
logo = "/images/projects/batch-request.webp"
logo_alt = "BatchRequest logo"
docs_url = "https://github.com/Lemric/BatchRequest#readme"
technologies = ["PHP", "Symfony", "Laravel", "API"]
+++

I built BatchRequest for applications where the number of HTTP round trips affects how quickly a client can assemble a screen.

The client sends a JSON array to a batch endpoint, usually `POST /batch`. Each operation specifies a method, a relative URL and headers, with an optional body. Independent operations can run in parallel. Dependent operations run in sequence. Results come back in the original order, so the client can match each response to its request.

## Handling partial failures

A failed operation doesn’t stop the others. Individual errors use the RFC 7807 problem details format. The same batch can contain JSON, HTML, binary content and empty responses. Multipart uploads are also supported.

Each operation counts separately toward API limits when using the Symfony rate limiter. In Symfony, the profiler shows timing, memory usage and request details for individual operations. The bundle supports Symfony 6.4 through 8.x. In Laravel, register the service provider and set a batch size limit in the configuration.

The library is available under the MIT license. The repository includes installation instructions and examples.
