# Security Policy

## About This Project

This repository contains cryptographic implementations developed for **educational and research purposes**.

The implementations are intended to demonstrate cryptographic concepts, algorithms, key generation, encryption/decryption, hashing, and related security principles.

**Important:** These implementations should not be used to protect real-world sensitive data or deployed in production without a thorough security review and appropriate testing.

## Supported Versions

This project is primarily maintained on the latest version available in the repository.

| Version        | Supported |
| -------------- | --------- |
| Latest         | ✅ Yes     |
| Older versions | ❌ No      |

## Reporting a Security Vulnerability

If you discover a security vulnerability, cryptographic weakness, implementation flaw, or other security issue, please report it responsibly.

Please **do not publicly disclose the vulnerability through GitHub Issues or pull requests before it has been reviewed.**

When reporting a vulnerability, include:

* A clear description of the issue
* The affected algorithm or component
* Steps to reproduce the issue
* A proof of concept, if available
* Potential security impact
* Suggested mitigation, if known

For sensitive vulnerabilities, use GitHub's private vulnerability reporting feature if it is enabled for this repository.

## Security Considerations

This project may contain implementations created specifically for learning purposes. They may not provide the same security guarantees as professionally audited cryptographic libraries.

In particular:

* Cryptographic algorithms should be implemented carefully to avoid subtle security flaws.
* Secure random number generation is important for cryptographic keys and nonces.
* Key management and secure key storage are outside the scope of basic demonstrations.
* Incorrect configuration or usage can weaken otherwise secure algorithms.
* Cryptographic implementations should be independently reviewed before being used in security-sensitive applications.
* Standard, well-maintained cryptographic libraries should generally be preferred for production systems.

## Responsible Disclosure

Security researchers and contributors are encouraged to report vulnerabilities responsibly and provide sufficient information to reproduce and understand the issue.

Please allow reasonable time for the issue to be investigated and addressed before publicly disclosing sensitive details.

## Disclaimer

This project is provided for **educational purposes**. No guarantee is made that the implementations are suitable for production use, secure against all attacks, or compliant with any particular security standard.

Use the code responsibly and at your own risk.
