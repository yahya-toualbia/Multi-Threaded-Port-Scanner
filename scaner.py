#Port Scaning
import socket
import threading
from queue import Queue,Empty

class PortScanner:
    def __init__(self, host:str, ports:list):
        self.socket = socket
        self.host = host
        self.ports = ports
        self.queue = Queue()
        self.results: list[dict] = []
        self.lock = threading.Lock()
    def _load_ports(self):
        while not self.queue.empty():
            try:
                self.queue.get_nowait()
                self.queue.task_done()
            except Empty:
                break

        for port in self.ports:
            self.queue.put(port)
        
    def _grab_banner(self, sock: socket.socket):
        sock.settimeout(1.5)
        try:
            data = sock.recv(1024)
            if data:
                return data.decode("utf-8", errors="replace").strip()
        except socket.timeout:
            pass
        except OSError:
            return None
        
        try:
            request = f"HEAD / HTTP/1.0\r\nHost: {self.host}\r\n\r\n".encode()
            sock.sendall(request)
            data = sock.recv(1024)
            if data:
                return data.decode("utf-8", errors="replace").strip()
        except OSError:
            return None

        return None
    def scan_single_port(self, port: int, timeout: float=1.0):
        with self.socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            banner :str = ""
            if sock.connect_ex((self.host,port)) == 0:
                msg =f"---Port {port} Is Open"
                status = "Open"
                banner = self._grab_banner(sock)
                if banner:
                   msg += f" | banner: {banner}"
                print(msg)
                
            else:
                print (f"---Port {port} Is Closed")
                status = "Closed"
            result ={
                        "port": port,
                        "status": status,
                        "banner": banner,
                    } 
            with self.lock:
                self.results.append(result)

    def scan_multi_ports(self, timeout: float=1.0):
        if self.queue.empty():
            self._load_ports()
        while True:
            try:
                port = self.queue.get_nowait()
            except Empty:
                break
            self.scan_single_port(port, timeout)
            self.queue.task_done()
        return self.results

    def multi_threads(self, threadnum : int=20, timeout: float=1.0):
        self._load_ports() 
        thread_list = []
        for t in range(threadnum):
            thread = threading.Thread(target=self.scan_multi_ports,args=(timeout,))
            thread_list.append(thread)
            thread.start()

        for thread in thread_list:
            thread.join()
        return self.results

