---
title: AWS Systems Manager Agent
slug: aws-systems-manager-agent
summary: Cross-platform management agent for Systems Manager commands, sessions, patching, inventory, and configuration.
vendor: Amazon
website: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html
category: rmm
updated: '2026-12-07'
updated_utc: '2026-12-07T17:09:54Z'
supported_os:
- name: Windows
  scope: Windows Server EC2 instances and supported hybrid managed nodes run the AmazonSSMAgent service.
  source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html
  source_party: first-party
- name: macOS
  scope: Supported EC2 Mac instances run a launchd-managed SSM Agent; EC2 macOS AMIs may include it by default.
  source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-macos.html
  source_party: first-party
- name: Linux
  scope: Supported Linux distributions run the amazon-ssm-agent service; package paths vary by distribution and package type.
  source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html
  source_party: first-party
indicators:
  binaries:
  - value: amazon-ssm-agent.exe
    role: Persistent Windows Systems Manager service image.
    source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html
    source_party: first-party
  paths:
  - value: C:\Program Files\Amazon\SSM\amazon-ssm-agent.exe
    role: Standard Windows Server SSM Agent executable path.
    source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html
    source_party: first-party
  - value: C:\ProgramData\Amazon\SSM\Logs\
    role: Windows SSM Agent logs; context only.
    source: https://docs.aws.amazon.com/systems-manager/latest/userguide/troubleshooting-ssm-agent.html
    source_party: first-party
    detect: false
  domains:
  - value: ssm.us-east-1.amazonaws.com
    role: Example region-specific Systems Manager service endpoint; shared AWS service.
    source: https://docs.aws.amazon.com/systems-manager/latest/userguide/troubleshooting-ssm-agent.html
    source_party: first-party
    detect: false
  - value: ssmmessages.us-east-1.amazonaws.com
    role: Example region-specific agent message and session endpoint; shared AWS service.
    source: https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-setting-up-messageAPIs.html
    source_party: first-party
    detect: false
  certificates: []
platform_indicators:
  macOS:
    processes:
    - value: amazon-ssm-agent
      role: macOS SSM Agent daemon.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-logs.html
      source_party: first-party
    paths:
    - value: /opt/aws/ssm/bin/amazon-ssm-agent
      role: macOS SSM Agent executable.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-logs.html
      source_party: first-party
    - value: /Library/LaunchDaemons/com.amazon.aws.ssm.plist
      role: macOS launchd service descriptor; context only.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html
      source_party: first-party
      detect: false
  Linux:
    processes:
    - value: amazon-ssm-agent
      role: Linux SSM Agent daemon.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-troubleshooting.html
      source_party: first-party
    paths:
    - value: /usr/bin/amazon-ssm-agent
      role: AWS-vended Linux package executable; SUSE-vended builds can use /usr/sbin instead.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-troubleshooting.html
      source_party: first-party
    - value: /usr/sbin/amazon-ssm-agent
      role: SUSE-vended Linux package variant.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-troubleshooting.html
      source_party: first-party
    - value: /var/log/amazon/ssm/amazon-ssm-agent.log
      role: Linux agent log; context only.
      source: https://docs.aws.amazon.com/systems-manager/latest/userguide/troubleshooting-ssm-agent.html
      source_party: first-party
      detect: false
recent_research:
- title: CVE-2026-134069 - Use of a default cryptographic key in AWS Windows Server AMI registration
  url: https://aws.amazon.com/security/security-bulletins/2026-197-aws/
  published_utc: '2026-11-23'
  scope_note: Windows Server AMIs released before 2026-09-09 with affected SSM Agent; in-place update does not replace the shared registration key.
- title: CVE-2026-89049 - Session Manager port forwarding server-side request forgery
  url: https://aws.amazon.com/security/security-bulletins/2026-107-aws/
  published_utc: '2026-09-10'
  scope_note: Authenticated remote-host port forwarding on SSM Agent before 3.3.4851.0.
- title: CVE-2026-81849 - SSM Agent aws:downloadContent path traversal
  url: https://aws.amazon.com/security/security-bulletins/2026-091-aws/
  published_utc: '2026-08-28'
  scope_note: Restricted SendCommand permission and affected SSM Agent versions before 3.3.4515.0.
cpe:
  status: matched
  identifiers:
  - cpe:2.3:a:amazon:amazon_ssm_agent:*:*:*:*:*:*:*:*
  source: https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon%20SSM%20Agent
  scope_note: Product-family CPE; the three listed vendor advisories each have narrower versions and preconditions.
cve_snapshot:
  checked_utc: '2026-12-07T17:02:00Z'
  window_start_utc: '2026-06-07'
  source: https://services.nvd.nist.gov/rest/json/cves/2.0
  cve_basis: vendor-advisory
  cves:
  - id: CVE-2026-134069
    published_utc: '2026-11-23'
    summary: Shared registration key on affected AWS Windows Server AMIs may expose management role credentials to a local user.
    score: 6.1
    score_version: '3.1'
    severity: Medium
    evidence_url: https://aws.amazon.com/security/security-bulletins/2026-197-aws/
    scope_note: Windows Server AMIs before 2026-09-09; replacing the instance is required because updating the agent alone does not rotate the key.
  - id: CVE-2026-89049
    published_utc: '2026-09-10'
    summary: Authenticated remote-host port forwarding can bypass the destination denylist and reach link-local credentials.
    score: 9.9
    score_version: '3.1'
    severity: Critical
    evidence_url: https://aws.amazon.com/security/security-bulletins/2026-107-aws/
    scope_note: SSM Agent before 3.3.4851.0; requires permissions to start the affected Session Manager document.
  - id: CVE-2026-81849
    published_utc: '2026-08-28'
    summary: Authenticated download-content request can write outside its intended directory, potentially leading to root code execution.
    score: 8.8
    score_version: '3.1'
    severity: High
    evidence_url: https://aws.amazon.com/security/security-bulletins/2026-091-aws/
    scope_note: SSM Agent before 3.3.4515.0 and constrained SendCommand use of AWS-DownloadContent.
windows_process_path_guard: true
---

# AWS Systems Manager Agent

## CPE and vulnerability identity

NVD CPE family: `cpe:2.3:a:amazon:amazon_ssm_agent:*:*:*:*:*:*:*:*`. [NVD CPE search](https://services.nvd.nist.gov/rest/json/cpes/2.0?keywordSearch=Amazon%20SSM%20Agent). Product-family CPE; the three listed vendor advisories each have narrower versions and preconditions.

## Application brief

AWS Systems Manager Agent runs on managed EC2 instances and supported hybrid nodes. It receives Systems Manager commands, starts Session Manager connections, performs inventory and patching tasks, and applies configuration. Its command channel gives an authorized cloud principal a way to execute work on an endpoint without an inbound management port. Presence of the binary shows an installed agent; successful cloud enrollment additionally requires instance or hybrid identity, IAM permissions, and service reachability. [AWS technical details](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html) describe the trust and credential model.

## Endpoint footprint

**Windows process and path**

- amazon-ssm-agent.exe — persistent AmazonSSMAgent service image at C:\Program Files\Amazon\SSM\amazon-ssm-agent.exe. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html)).
- C:\ProgramData\Amazon\SSM\Logs\ — service logs; context only. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/troubleshooting-ssm-agent.html)).

**macOS process and paths**

- amazon-ssm-agent — daemon under /opt/aws/ssm/bin/amazon-ssm-agent. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-logs.html)).
- /Library/LaunchDaemons/com.amazon.aws.ssm.plist — launchd service descriptor; context only. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html)).

**Linux process and paths**

- amazon-ssm-agent — daemon at /usr/bin/amazon-ssm-agent for AWS-vended packages; SUSE repository packages may use /usr/sbin/amazon-ssm-agent. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-troubleshooting.html)).
- /var/log/amazon/ssm/amazon-ssm-agent.log — diagnostic log; context only. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/troubleshooting-ssm-agent.html)).

Check package origin and live service state. The Windows query is path guarded; the Linux path alternatives reflect real package variants rather than duplicate products.

## Operating system support

- **Windows:** Windows Server managed nodes run the AmazonSSMAgent service. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html)).
- **macOS:** Supported EC2 Mac instances run a launchd-managed SSM Agent. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-macos.html)).
- **Linux:** Supported distributions run the amazon-ssm-agent service, including package-specific systemd units. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html)).

## Network telemetry

The agent initiates outbound HTTPS to region-specific Systems Manager and message endpoints. The example us-east-1 hosts are shared service destinations and are contextual leads only. AWS says newer agents prefer ssmmessages where allowed; ec2messages is relevant to older-region and permission configurations. Tie network events to the agent process and the managed instance's AWS Region before attribution. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-setting-up-messageAPIs.html)).

## Signing certificates

AWS documents cryptographic verification of Linux deb and rpm SSM Agent packages. That package signature is not a Windows Authenticode leaf certificate. No product-scoped, current Windows signer certificate or macOS Team ID was verified here; inspect the actual deployed build before writing a signing rule. ([first party](https://docs.aws.amazon.com/systems-manager/latest/userguide/verify-agent-signature.html)).

## Company and iconography

Amazon.com, Inc. was founded in 1994 in the United States. AWS publishes Systems Manager under its AWS brand, with the standard AWS service icon family; the endpoint agent is not a separate company. The founding fact is sourced to [Amazon's company history](https://press.aboutamazon.com/1997/3/amazon-com-announces-new-pricing-and-twice-as-many-titles). An icon is not treated as an endpoint indicator.

## Analyst notes

Confirm the SSM-managed-node identity, IAM instance profile or hybrid activation, Region, Session Manager and Run Command permissions, automation history, and command documents. Review CloudTrail and agent logs around unexpected sessions or commands. A bundled agent on an AMI can be stopped or unenrolled, so process and path evidence should be correlated with recent service traffic.

## TPRM intake considerations

Request the AWS account and organization structure, IAM least-privilege design for SendCommand and StartSession, MFA and approval controls, session logging, encryption keys, document allowlists, patch and agent update policy, credential isolation, hybrid-node registration, region and data residency, log retention, and incident response for compromised cloud principals. Clarify who can run shell commands, port forwards, or software installation through the management plane.

## CVEs published in the past six months

**Publisher advisory CVEs: at least 3.** The publisher's linked advisories assign these CVE IDs in the 2026-06-07 through 2026-12-07 UTC publication window; checked 2026-12-07T17:02:00Z. This list comes from product-scoped publisher advisories rather than a complete NVD CPE association; scores and affected versions come from the advisory when available. Verify the installed version before treating an endpoint as vulnerable. This is a minimum observed list.

| CVE | Published UTC | What it was | CVSS score |
| --- | --- | --- | --- |
| [CVE-2026-134069](https://aws.amazon.com/security/security-bulletins/2026-197-aws/) | 2026-11-23 | Shared registration key on affected AWS Windows Server AMIs may expose management role credentials to a local user. [Vendor confirmation](https://aws.amazon.com/security/security-bulletins/2026-197-aws/) | 6.1 (v3.1, Medium) |
| [CVE-2026-89049](https://aws.amazon.com/security/security-bulletins/2026-107-aws/) | 2026-09-10 | Authenticated remote-host port forwarding can bypass the destination denylist and reach link-local credentials. [Vendor confirmation](https://aws.amazon.com/security/security-bulletins/2026-107-aws/) | 9.9 (v3.1, Critical) |
| [CVE-2026-81849](https://aws.amazon.com/security/security-bulletins/2026-091-aws/) | 2026-08-28 | Authenticated download-content request can write outside its intended directory, potentially leading to root code execution. [Vendor confirmation](https://aws.amazon.com/security/security-bulletins/2026-091-aws/) | 8.8 (v3.1, High) |

## Threat intelligence and security research

- [CVE-2026-134069 - Use of a default cryptographic key in AWS Windows Server AMI registration](https://aws.amazon.com/security/security-bulletins/2026-197-aws/) — AWS, 2026-11-23; Windows AMI and registration-key scope.
- [CVE-2026-89049 - Session Manager port forwarding server-side request forgery](https://aws.amazon.com/security/security-bulletins/2026-107-aws/) — AWS, 2026-09-10; authenticated remote-host session scope.
- [CVE-2026-81849 - SSM Agent aws:downloadContent path traversal](https://aws.amazon.com/security/security-bulletins/2026-091-aws/) — AWS, 2026-08-28; affected agent and SendCommand scope.

## Sources and credits

- [AWS SSM Agent technical details](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-technical-details.html) (first party; agent behavior, Windows path, identity)
- [AWS supported OS service checks](https://docs.aws.amazon.com/systems-manager/latest/userguide/ssm-agent-status-and-restart.html) (first party; Windows, macOS, Linux services)
- [AWS Linux package path differences](https://docs.aws.amazon.com/systems-manager/latest/userguide/patch-manager-troubleshooting.html) (first party; exact executable paths)
- [AWS Systems Manager endpoints](https://docs.aws.amazon.com/systems-manager/latest/userguide/systems-manager-setting-up-messageAPIs.html) (first party; region and message transport)
- [AWS security bulletins](https://aws.amazon.com/security/security-bulletins/) (first party; product-specific vulnerability scope)
