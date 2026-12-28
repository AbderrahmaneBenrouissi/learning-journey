# 🛡️ Cybersecurity Fundamentals

> 📝 My personal summarized notes from the CyberForge learning path, with simple examples to understand each concept.

---

## 🔐 CIA Triad

- **Confidentiality** 🔒: Making the file/secret accessible only to users who have permissions.
  > 💡 *Example*: A bank account file or a personal file on Linux with `chmod 600` — only the owner can read it.

- **Integrity** ✍️: No one can edit or manipulate the data without permission; information stays accurate.
  > 💡 *Example*: A student trying to change grades in the school system, or someone changing the amount in a bank transfer.

- **Availability** ⚡: Authorized users can access the information whenever they need it, even during an attack.
  > 💡 *Example*: Using backups or DDoS protection so a website stays online and users can still log in.

---

## 🪪 AAA (Authentication, Authorization, Accounting)

- **Authentication** 🔑: Proving that you are that user.
  > 💡 *Example*: Entering username + password or using a fingerprint to log in.

- **Authorization** 🛂: Giving permissions to a user (e.g., root has full permissions, normal user has limited permissions).
  > 💡 *Example*: A normal user cannot run `sudo` commands, but the root/admin can.

- **Accounting** 🧾: Tracking every step/action the user does.
  > 💡 *Example*: System logs (`/var/log/auth.log`) recording who logged in, at what time, and what command they ran.

---

## ⛓️ Threats, Vulnerabilities, Risks & Attacks

They are connected like a chain: a threat exploits a vulnerability, creating a risk, which leads to an attack.

> 💡 *Example*:
> - **Vulnerability** 🐛: An outdated, unpatched web server.
> - **Threat** 🎭: An attacker who wants to break into it.
> - **Risk** ⚠️: The possibility of data loss or system compromise.
> - **Attack** 💥: The attacker actually exploiting the vulnerability.

---

## 🛠️ Security Controls

- **Preventive** 🚧: Before the attack — fixing the vulnerability so the attacker cannot exploit it.
  > 💡 *Example*: Installing security patches, configuring a firewall, enabling 2FA.

- **Detective** 🔍: When/after the attack happens — discovering and knowing about it so we can correct it.
  > 💡 *Example*: An IDS/SIEM alert, failed login alerts, or reviewing logs to spot suspicious activity.

- **Corrective** 🩹: When we find an attack and stop/drop it, then fix where the attacker came from.
  > 💡 *Example*: Blocking the attacker's IP, isolating the infected machine, restoring from a backup, and patching the entry point.

---

## 🧱 Defense in Depth & Security Principles

Using multiple layers of security, like a wall, a dog, and a door with one key. If one layer fails, the next layer still protects the system.

> 💡 *Example in IT*: Firewall (wall) + Antivirus/EDR (dog) + Strong password/2FA (locked door) + Backups (safe copy) + Network segmentation. Even if one layer fails, the others keep the system safe.

---

## 🎯 Cybersecurity Domains & Specialties

- **SOC (Security Operations Center)** 📊: Monitoring and detecting security events 24/7.
  > 💡 *Example*: Analysts watching alerts from firewalls and logs.

- **Red Team** 🔴: Ethical attackers who test the defenses by simulating attacks.
  > 💡 *Example*: Penetration testers trying to find weaknesses before real attackers do.

- **Blue Team** 🔵: Defenders who monitor, detect, and respond to attacks.
  > 💡 *Example*: Incident responders blocking malicious traffic and fixing compromised systems.

---

> ✅ *Note*: These are my own summarized notes for educational purposes.
