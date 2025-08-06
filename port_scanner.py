import socket
import concurrent.futures

COMMON_PORTS = {
    21: "FTP",
    22: "SSH",
    23: "Telnet",
    25: "SMTP",
    53: "DNS",
    80: "HTTP",
    110: "POP3",
    143: "IMAP",
    443: "HTTPS",
    3306: "MySQL",
    3389: "RDP"
}

def scan_port(ip, port):
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(1)
            result = sock.connect_ex((ip, port))
            if result == 0:
                service = COMMON_PORTS.get(port, "Unknown")
                return (port, service)
    except Exception:
        pass
    return None

def run_scanner(target_ip, ports_to_scan):
    print(f"\n[+] Scanning {target_ip}...\n")
    open_ports = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=100) as executor:
        results = executor.map(lambda p: scan_port(target_ip, p), ports_to_scan)

    for result in results:
        if result:
            port, service = result
            print(f"[OPEN] Port {port}: {service}")
            open_ports.append(result)

    if not open_ports:
        print("[-] No open ports found.")
    else:
        print(f"\n[✓] Scan complete. {len(open_ports)} open ports found.")

if __name__ == "__main__":
    target = input("Enter target IP or hostname: ")
    try:
        ip = socket.gethostbyname(target)
    except socket.gaierror:
        print("[-] Invalid hostname.")
        exit(1)
    
    ports = list(COMMON_PORTS.keys())
    run_scanner(ip, ports)
