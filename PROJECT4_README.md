# Cyber Security — Project 4: System Vulnerability Checklist

**DecodeLabs Industrial Training Kit | Batch 2026**
*(Optional Mastery Phase — Risk Assessment track)*

## 📌 Overview

This project shifts from writing cryptographic logic (Project 2) to
**Blue Team defense**: auditing a real system for vulnerabilities the
way a security analyst would. The mindset is **proactive hardening**,
not reactive fixing — you're building "the Auditor's Eye."

## 🎯 Goal

Create a checklist to identify basic security vulnerabilities on a
system, then produce a professional Vulnerability Report proving the
system was assessed and hardened.

## ✅ Key Requirements

- [x] Check for weak passwords / weak authentication practices
- [x] Check software update status
- [x] Identify unsafe user practices
- [x] Risk-rank findings (Critical / High / Medium / Low)
- [x] Produce a 1-page Vulnerability Report

## 🛡️ The 4-Step Checklist

| Step | Focus | What's Checked |
|------|-------|-----------------|
| **1. Identity Front Door** | Passwords & MFA | Long passphrases over forced rotation; phishing-resistant MFA (passkeys/FIDO2) over SMS codes |
| **2. Software Decay & Patch Management** | Updates | OS updates enforced, browser/AV up to date, no Shadow IT (unapproved apps) |
| **3. Human Perimeter** | User practices | Guest account disabled, no privilege creep in admin groups, no plaintext credentials, screen lock enabled, no rogue USB devices |
| **4. Network & Endpoint Hygiene** | Firewall & Encryption | OS firewall active and blocking inbound traffic; full-disk encryption active (BitLocker/FileVault/LUKS) |

## 🧰 The Auditor's Toolkit (Execution Matrix)

| Security Check | Windows (PowerShell) | macOS (Terminal) |
|----------------|----------------------|-------------------|
| Verify Firewall | `Get-NetFirewallProfile` | `socketfilterfw --getglobalstate` |
| Check Encryption | `Get-BitLockerVolume` | `fdesetup status` |
| Audit Admin Rights | `Get-LocalGroupMember` | `dscl . -read /Groups/admin` |
| Find Shadow IT | `Get-ItemProperty` | `ls /Applications` |
| Search for Updates | `Get-WUList` | `softwareupdate -l` |

## 📂 Files

| File | Description |
|------|--------------|
| `vulnerability_checklist.py` | Cross-platform (Windows/macOS/Linux) Python auditor that runs the read-only checks above and prints a risk-ranked report |
| `VULNERABILITY_REPORT_TEMPLATE.md` | The 1-page deliverable template (Diagnosis → Treatment → Proof) |
| `PROJECT4_README.md` | This documentation file |

## 🚀 How to Run

```bash
python3 vulnerability_checklist.py
```

The script will:
1. Detect your OS automatically
2. Run the native read-only commands relevant to your platform
3. Print a report sorted by risk level (Critical → Informational)
4. Flag items that need manual, human verification (things a script
   can't reliably check, like whether you have sticky notes with
   passwords on your monitor)

> ⚠️ **This script is read-only / diagnostic.** It never changes any
> system setting — it only reports on the current state. Some checks
> (BitLocker, admin group membership) need administrator/root
> privileges to return complete results.

### Example Output
```
[CRITICAL] Full-disk encryption active (FileVault/BitLocker/LUKS)
  Category : Step 4: Endpoint Hygiene - Disk Encryption (The Vault)
  Status   : FAIL
  Evidence : Protection Off

[HIGH] OS firewall active & blocking inbound traffic
  Category : Step 4: Network Hygiene - Firewall (The Shield)
  Status   : PASS
  Evidence : Firewall is enabled. (State = 1)
```

## 📊 Risk Categorization (CVSS-style)

| Risk Level | CVSS Range | Example |
|------------|-----------|---------|
| **Critical** | 9.0 – 10.0 | Unauthenticated Remote Code Execution, databases without passwords |
| **High** | — | Unpatched browsers, no MFA on admin accounts |
| **Medium** | — | Missing security headers, overly permissive local permissions |
| **Low** | — | Outdated non-essential apps (e.g. an old Spotify build) |

## 📝 The Deliverable: Vulnerability Report

To pass this track, run the 4-step checklist on your **own primary
computer** and submit a professional, 1-page report with three
sections (see `VULNERABILITY_REPORT_TEMPLATE.md`):

1. **Flaws Found** — at least 3 specific security flaws, with CVSS-style
   risk ratings
2. **Remediation Actions** — the exact steps taken to fix each flaw
   (e.g. enabling WPA3, deleting the Guest account, patching a
   vulnerable browser)
3. **Hardened Verification** — final terminal/PowerShell output proving
   the system is now secure (e.g. `FileVault is On`, firewall active)

**Philosophy:** this isn't theoretical. You can't defend an enterprise
if you can't secure your own perimeter.

## 🌐 Why This Matters at Scale

This exact checklist mirrors real enterprise compliance frameworks:

- **ISO 27001:2022** — Annex A 8.9 (Configuration Management), 8.16 (Monitoring)
- **SOC 2** — CC6 (Logical & Physical Access Controls), CC7 (System Operations/Patching)
- **CIS Critical Security Controls v8** — Control 1 & 2 (Asset Inventory)

Startups and large corporations use legally binding versions of this
same checklist to prove their security posture to regulators and
customers.

## 🔑 Key Skills Practiced

- System security fundamentals
- Risk assessment & CVSS-style categorization
- Cross-platform CLI security auditing (PowerShell / Terminal)
- Writing a professional security report

---
*Part of the DecodeLabs Cyber Security Industrial Training Kit — Batch 2026.*
