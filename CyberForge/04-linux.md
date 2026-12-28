# 🐧 Linux Fundamentals & System Administration

> 📝 My personal summarized notes from CyberForge learning path, with simple commands and examples.

---

## 🐧 Introduction to Linux

- **Linux**: An open-source operating system kernel; distributions (distros) bundle it with tools and a package manager.
- **Common distros**: Ubuntu, Debian, Fedora, Arch, Kali (security-focused).
- **Kernel** ⚙️: Core of the OS — manages hardware, processes, memory, and drivers.
- **Shell / Terminal** 💻: Text interface used to run commands and scripts.
- Linux is widely used in servers, cloud, and cybersecurity.

> 💡 *Example*: Most web servers run Linux because it is stable, lightweight, and highly configurable.

---

## 📁 Files and Directories

- Everything in Linux is treated as a file (including devices and directories).
- **Filesystem Hierarchy**:
  - `/` → root of the filesystem
  - `/home` 🏠 → user home directories
  - `/root` 🔒 → root user's home
  - `/etc` ⚙️ → configuration files
  - `/var` 📊 → variable data (logs, spool)
  - `/bin`, `/usr/bin` 🛠️ → commands/binaries
  - `/tmp` 🗑️ → temporary files
  - `/dev` 🔌 → device files

### Basic Navigation & File Commands
- `pwd` → show current directory
- `ls -la` → list files (including hidden)
- `cd /path` → change directory
- `mkdir folder` → create directory
- `touch file.txt` → create empty file
- `cp`, `mv`, `rm` → copy, move, remove
- `cat`, `less` → view file content

> 💡 *Example*: `cd /etc && cat hosts` shows the local hostname mappings file.

---

## 💻 Linux Terminal and Bash Scripting (1 & 2)

### Terminal Basics
- Commands + options + arguments: `ls -l /home`
- Pipes and redirection:
  - `|` sends output to another command
  - `>` overwrite output to file
  - `>>` append output to file

> 💡 *Example*: `cat /etc/passwd | grep root` filters lines containing `root`.

### Bash Scripting
- A script is a text file containing Linux commands executed in order.
- Starts with a **shebang**: `#!/bin/bash`
- Variables: `name="Abderrahmane"` → `echo "Hello $name"`
- Make executable: `chmod +x script.sh` then run `./script.sh`
- Basics of conditionals (`if`), loops (`for`, `while`), and exit codes.

> 💡 *Example*:
> ```bash
> #!/bin/bash
> echo "Hello $USER"
> mkdir -p backup
> cp notes.txt backup/
> echo "Backup done"
> ```

---

## 👥 Users and Groups (UID & GID)

- **UID (User ID)** 🆔: Unique number identifying a user.
  - `root` usually has UID `0`.
- **GID (Group ID)** 👥: Unique number identifying a group.
- **Why UID/GID?** Linux uses numbers internally to control access and ownership.
- Important files:
  - `/etc/passwd` → user accounts info
  - `/etc/shadow` → encrypted passwords
  - `/etc/group` → groups info

### Useful Commands
- `id` → show current UID, GID, and groups
- `whoami` → current username
- `useradd`, `passwd`, `usermod`, `userdel` → manage users
- `groupadd`, `groups` → manage/view groups
- `sudo` → run command as superuser

> 💡 *Example*: A normal user cannot edit system files in `/etc`; `root` (UID 0) can because of higher privileges.

---

## 🔐 File Permissions

- Each file has permissions for: **Owner (user)**, **Group**, **Others**.
- Permission types:
  - `r` = Read (4)
  - `w` = Write (2)
  - `x` = Execute (1)
- Shown as `rwxr-xr--` or numeric like `754`.
- Commands:
  - `ls -l` → view permissions
  - `chmod` → change permissions
  - `chown` → change owner
  - `chgrp` → change group

> 💡 *Example*:
> - `chmod 600 secret.txt` → only owner can read/write (good for **Confidentiality**).
> - `chmod +x script.sh` → allow execution.
> - `chmod 755 folder` → owner rwx, group/others r-x.

---

## ⚙️ Processes and Services

- **Process** 🔄: A running instance of a program; each has a **PID**.
- **Service / Daemon** 🛰️: Background process providing functionality (e.g., SSH, web server).

### Commands
- `ps aux` / `top` / `htop` → view running processes
- `kill <PID>` / `kill -9 <PID>` → stop a process
- `systemctl status/start/stop/restart/enable <service>` → manage services (systemd)
- `journalctl` → view system logs

> 💡 *Example*: `systemctl status ssh` checks if the SSH service is running.

---

## ⏰ Scheduled Tasks

- **Cron** 🕰️: Runs commands/scripts automatically at scheduled times.
- Edit your cron jobs: `crontab -e`
- View cron jobs: `crontab -l`
- Format: `minute hour day-of-month month day-of-week command`

> 💡 *Example*:
> `0 2 * * * /home/user/backup.sh` → runs backup script every day at 02:00 AM.
- `at` can also run a one-time scheduled task.

---

## 🌐 Network Configuration

- View interfaces/IPs: `ip a` (or older `ifconfig`)
- View routing table: `ip route`
- Test connectivity: `ping 8.8.8.8`
- DNS settings: `/etc/resolv.conf`
- Local host mappings: `/etc/hosts`
- Network config files vary by distro (e.g., Netplan on Ubuntu, NetworkManager, `/etc/network/interfaces` on Debian).

> 💡 *Example*: If a server cannot resolve a domain, check `/etc/resolv.conf` and test with `ping` and `nslookup`/`dig`.

---

## 🎯 Why Linux Matters in Cybersecurity

- **Confidentiality** 🔒: File permissions (`chmod 600`), user separation, encryption.
- **Integrity** ✍️: Controlled write access, hashes, logs.
- **Availability** ⚡: Service management (`systemctl`), monitoring processes.
- **AAA**:
  - **Authentication**: `passwd`, SSH keys, `/etc/shadow`.
  - **Authorization**: UID/GID, `sudo`, permissions.
  - **Accounting**: System logs, `journalctl`, cron logs.
- Understanding Linux is essential for SOC, Blue Team, Red Team, and server administration.

---

> ✅ *Note*: These are my own summarized notes and command practice for educational purposes only.
