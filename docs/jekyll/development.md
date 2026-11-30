---
title: Development
layout: default
nav_order: 2
parent: nutri-matic
---

# Development

Use Python 3.11 and install the project with `make install`.

Run the format, lint, type, dependency and test targets before opening a pull request.

Build documentation with `make build-docs`. For a local preview, run
`make run` in `docs/jekyll` (Docker Compose is required), then open
[localhost:4000/nutri-matic/](http://localhost:4000/nutri-matic/).
Stop the preview with `make stop`.

The image conversion utility requires native Cairo libraries (for example,
`libcairo2` on Debian and Ubuntu). Sphinx mocks CairoSVG for API documentation
only; this does not validate native image conversion.

See the [contribution agreement]({{ site.repo_url }}/blob/master/cla/v2/agreement.md)
and [privacy policy]({{ site.repo_url }}/blob/master/cla/v2/privacy.md).
