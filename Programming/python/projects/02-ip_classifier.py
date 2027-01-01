print("=== IP Address Classifier & Privacy Checker ===")

IP_address = input("Enter an IP address to check: ").strip()
octets = IP_address.split('.')

#  1 التحقق من صحة عنوان IP
is_valid = (
    len(octets) == 4
    and all(octet.isdigit() and 0 <= int(octet) <= 255 for octet in octets)
    and 1 <= int(octets[0]) <= 255  # استبعاد 0 كأول جزء لأنه Reserved/غير صالح
)

if not is_valid:
    print("Invalid IP address format.")
else:
    print("Valid IP address.")

    first_octet = int(octets[0])
    second_octet = int(octets[1])

# 2 تصنيف عنوان IP بناءً على الجزء الأول   
    if 1 <= first_octet <= 126:
        classification = "Class A"
    elif first_octet == 127:
        classification = "Loopback"
    elif 128 <= first_octet <= 191:
        classification = "Class B"
    elif 192 <= first_octet <= 223:
        classification = "Class C"
    elif 224 <= first_octet <= 239:
        classification = "Class D (Multicast)"
    elif 240 <= first_octet <= 255:
        classification = "Class E (Experimental)"
    else:
        classification = "Unknown"
# 3  تحديد نوع عنوان IP (عام، خاص، أو Loopback)
    if first_octet == 127:
        ip_type = "Loopback 🔄"
    elif (
        first_octet == 10
        or (first_octet == 172 and 16 <= second_octet <= 31)
        or (first_octet == 192 and second_octet == 168)
    ):
        ip_type = "Private 🔒"
    else:
        ip_type = "Public 🌍"
# 4 ' التقرير النهائي '
    print(f"\nIP Address: {IP_address}")
    print(f"Classification: {classification}")
    print(f"IP Type: {ip_type}")

# 5 ملاحظة أمنية
    print("\nSecurity Note:")
    if ip_type == "Private 🔒":
        print("- Private IPs are not routable on the Internet; they require NAT to communicate outside the local network.")
    elif ip_type == "Loopback 🔄":
        print("- Loopback is used for localhost communication and stays inside the device.")
    else:
        print("- Public IPs are globally routable; expose only necessary services and use a firewall.")
