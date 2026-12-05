---
title: Unity Pipeline documentation
aliases:
  - Pipeline Documentation
tags:
  - source/documentation
  - unity
  - pipeline
url: https://docs.unity3d.com/Packages/com.unity.pipeline@1.0/manual/index.html
publisher: Unity Technologies
accessed: 2026-12-05
visibility: public
publish: true
---

# Unity Pipeline documentation

## Original sources

- [Unity Pipeline package](https://docs.unity.com/en-us/unity-cli/unity-pipeline/unity-pipeline-package), last updated 2026-11-27.
- [Pipeline Documentation](https://docs.unity3d.com/Packages/com.unity.pipeline@1.0/manual/index.html).
- [Connectivity](https://docs.unity3d.com/Packages/com.unity.pipeline@1.0/manual/connectivity.html).
- [Changelog](https://docs.unity3d.com/Packages/com.unity.pipeline@1.0/changelog/CHANGELOG.html).

Publisher: Unity Technologies. All pages were accessed 2026-12-05. At that time
the `@1.0` manual resolved to package 1.0.1; the minor-version URL is not an
immutable archive. The changelog dates 1.0.1 to 2026-11-19 and the first stable
1.0.0 to 2026-11-11.

## Findings

Pipeline is the package that connects Unity CLI commands to a running Editor.
The installation guide names Unity 6.0 or later as a prerequisite. The manual
and connectivity page describe local command access and connection details.
Pipeline 0.8.0 and later uses loopback-only listening with authenticated
requests; earlier versions listened on all interfaces. Authentication does not
limit an authorized command's local permissions.

The [[Sources/Unity/Unity CLI release history|CLI release notes]] document a
specific exception: Editors 6000.5.0 through 6000.5.2 cannot run Pipeline;
6000.5.3f1 or later is the documented correction.

## Concepts

- [[Concepts/Game Development/Unity Pipeline command-and-verification loop|Pipeline command-and-verification loop]]
- [[Concepts/Game Development/Unity agent automation safety|Unity agent automation safety]]

## Verification and limitations

The package overview, prerequisites, installation, connection guidance,
relevant changelog history, and command index were read. Connectivity and the
command reference were read only in relevant sections, not exhaustively. No
Editor connection, package installation, or runtime behavior was tested.
