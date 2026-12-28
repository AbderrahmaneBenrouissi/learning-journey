# 🌐 Networking Fundamentals & Packet Tracer Labs

> 📝 My personal summarized notes from CyberForge learning path, with simple examples and practical labs from Cisco Packet Tracer.

---

## 🧭 Introduction to Networks

- **Network**: A group of connected devices that can communicate and share resources.
- **Why networks?** Sharing data, printers, internet access, and services.
- **Types**:
  - **LAN** 🏠: Local Area Network (small area like home/school).
  - **WAN** 🌍: Wide Area Network (large area like countries/internet).
  - **PAN / MAN** (Personal / Metropolitan) — basics.

> 💡 *Example*: Your home devices connected to one router form a LAN; connecting that LAN to the internet connects it to a WAN.

---

## 🧩 Network Components

- **End Devices** 💻: PCs, laptops, phones, servers.
- **Intermediary Devices** 🔀: Switches, routers, access points, firewalls.
- **Media** 🔌: Copper cables (Ethernet), fiber optics, wireless (Wi-Fi).
- **Network Interface Card (NIC)** 🖧: Hardware that lets a device join a network.

> 💡 *Example*: A PC (end device) connects via Ethernet cable (media) to a switch (intermediary device).

---

## 📡 Communication and Addressing

- **MAC Address** 🏷️: Physical address unique to a NIC (Layer 2). Example: `00:1A:2B:3C:4D:5E`
- **IP Address** 🌐: Logical address used for routing across networks (Layer 3). Example: `192.168.1.10`
- **Port Numbers** 🚪: Identify specific services on a device. Example: `80` HTTP, `443` HTTPS, `22` SSH, `53` DNS.
- **Unicast / Broadcast / Multicast** 📢:
  - Unicast → one-to-one
  - Broadcast → one-to-all in the local network
  - Multicast → one-to-many (group)

> 💡 *Example*: A PC sends data to a server: MAC addresses change hop-by-hop, while source/destination IP addresses stay the same end-to-end.

---

## 🏗️ Networking Frameworks and Models

### OSI Model (7 Layers) 📚
1. **Physical** — cables, signals
2. **Data Link** — MAC, switches
3. **Network** — IP, routers
4. **Transport** — TCP/UDP, ports
5. **Session** — session management
6. **Presentation** — encryption/encoding/format
7. **Application** — HTTP, DNS, FTP (user services)

### TCP/IP Model (4 Layers) 🧱
1. **Network Access** (Physical + Data Link)
2. **Internet** (Network)
3. **Transport**
4. **Application** (Session + Presentation + Application)

> 💡 *Example*: When you open a website, data goes down the OSI layers on your PC, travels through the network, and goes up the layers on the server.

---

## 🔀 Routing and Switching

- **Switch** 🔌: Connects devices inside the **same LAN**, works mainly with **MAC addresses** (Layer 2).
- **Router** 🧭: Connects **different networks**, works with **IP addresses** (Layer 3), chooses the best path.
- **Routing** 🗺️: The process of choosing paths between networks.
- **Switching** 🔁: Forwarding frames inside a local network.

> 💡 *Example*: Two PCs in the same room communicate through a switch. To reach a website on the internet, traffic goes through the router.

---

## 📥 Dynamic Host Configuration Protocol (DHCP)

- **DHCP** gives devices IP addresses automatically (IP, subnet mask, gateway, DNS).
- Avoids manual configuration mistakes.
- Uses **UDP ports 67 (server) and 68 (client)**.
- Process: **DORA** 🔄
  - **D**iscover
  - **O**ffer
  - **R**equest
  - **A**cknowledge

> 💡 *Example*: Your phone joins Wi-Fi and automatically gets `192.168.1.25` from the router’s DHCP server.

---

## 🔄 Network Address Translation (NAT)

- **NAT** translates **private IPs** to **public IPs** and vice versa.
- Allows many private devices to share one public IP to access the internet.
- Private ranges: `10.0.0.0/8`, `172.16.0.0/12`, `192.168.0.0/16`.

> 💡 *Example*: Your home devices use `192.168.1.x`; the router translates them to its public IP when accessing the internet.

---

## 📜 Famous Network Protocols

- **HTTP / HTTPS** 🌐: Web browsing (HTTPS is encrypted).
- **DNS** 🧭: Converts domain names to IP addresses (`google.com` → IP).
- **DHCP** 📥: Automatic IP configuration.
- **FTP / SFTP** 📁: File transfer (SFTP is secure).
- **SSH** 🔐: Secure remote login (port 22).
- **SMTP / IMAP / POP3** 📧: Email sending/receiving.
- **TCP vs UDP** ⚖️:
  - **TCP**: reliable, connection-oriented (web, email, file transfer).
  - **UDP**: fast, connectionless (DNS queries, video/voice streaming).

> 💡 *Example*: `ping` uses ICMP to test connectivity between devices.

---

## 🧪 Practical Labs — Cisco Packet Tracer

### Practice 1: Building Basic Network Topology 🏗️
- Built a simple topology with PCs, a switch, and a router.
- Connected devices with correct cables.
- Verified connectivity using `ping`.

### Practice 2: Communication and Addressing 📡
- Configured IP addresses and subnet masks on end devices.
- Tested communication inside the same network.
- Observed MAC vs IP behavior in Packet Tracer simulation mode.

### Practice 3: Routing and Switching 🔀
- Configured routing between different networks.
- Tested switching inside LAN and routing between LANs.
- Checked connectivity between hosts across routers.

### Practice 4: Simulating Full Internet Connectivity 🌍

- Built a full topology:
  - **LAN**: PCs + Switch
  - **Gateway Router**: connects LAN to the external network and performs NAT
  - **Simulated ISP / Internet Router**
  - **External Server(s)**: Web Server and DNS Server
- Configured IP addressing and DHCP for internal LAN devices.
- Configured **NAT (PAT / Overload)** on the gateway router to translate private IPs into one public IP.
- Configured **default routes** (`0.0.0.0/0`) toward the ISP/Internet side.
- Set up **DNS** so internal PCs can resolve domain names to the web server IP.
- Tested connectivity from LAN PCs to the external web server using `ping` and the Packet Tracer **Web Browser (HTTP)**.

> 💡 *Result*: Internal private devices successfully reached external services through NAT and routing.
> 🔐 *Security note*: NAT hides internal private IPs from the external network, and the gateway router acts as the main control point for traffic between LAN and Internet.

---

## 🎯 Why Networking Matters in Cybersecurity

- You cannot secure what you do not understand.
- **Confidentiality**: Encrypt traffic (HTTPS, SSH, VPN) and segment networks.
- **Integrity**: Protect protocols from tampering (e.g., use TLS, secure DNS).
- **Availability**: Design resilient networks (redundancy, firewalls, DDoS protection).
- **AAA**: Network devices use authentication (SSH logins), authorization (privileged levels), and accounting (logs/syslog).
- Understanding **DHCP/NAT/DNS/ARP** is essential for detecting attacks like spoofing, rogue DHCP, DNS poisoning, and lateral movement.

---

> ✅ *Note*: These are my own summarized notes and lab observations for educational purposes only.
