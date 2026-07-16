# Code Signing Policy

Free code signing provided by [SignPath.io](https://about.signpath.io/), certificate by [SignPath Foundation](https://signpath.org/).

## Scope

This policy covers only the official `IOSoccer Mod Manager.exe` built from `app.py` in this repository. IOSoccer, Steam, catalogue metadata, screenshots, external download links, and all third-party mod packages are excluded and are never signed by this project.

Current releases remain unsigned until SignPath Foundation accepts the manager artifact. Signed manager releases will be identified in their release notes and verifiable with Windows Authenticode.

## Build and approval process

1. Manager source is committed to the default branch and tagged.
2. GitHub Actions compiles the source and builds the executable on a clean Windows runner from declared dependencies.
3. The designated approver reviews the exact source revision and confirms that no third-party mod payload is present in the signing artifact.
4. SignPath signs only the approved manager executable with its HSM-protected key.
5. The signature is verified before the checksum and release asset are published.

## Project roles

- Committer and reviewer: [SyroxXploits](https://github.com/SyroxXploits)
- Signing approver: [SyroxXploits](https://github.com/SyroxXploits)

Third-party contributions require maintainer review before merge. Repository and signing accounts must use multi-factor authentication.

See [third-party notices](THIRD_PARTY_NOTICES.md), [privacy](PRIVACY.md), and [security](SECURITY.md).
