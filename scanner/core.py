"""Lógica do scanner de portas usando sockets e threading."""

import socket
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from .services import get_service_name


def scan_single_port(host: str, port: int, timeout: float = 1.0) -> dict:
    """Tenta conectar em uma porta. Retorna dicionário com resultado."""
    sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    sock.settimeout(timeout)
    try:
        result = sock.connect_ex((host, port))
        status = "open" if result == 0 else "closed"
        return {
            "port": port,
            "status": status,
            "service": get_service_name(port),
        }
    except socket.gaierror:
        return {"port": port, "status": "error", "service": "Host inválido"}
    except Exception:
        return {"port": port, "status": "closed", "service": get_service_name(port)}
    finally:
        sock.close()


def scan_ports(
    host: str,
    ports: list,
    timeout: float = 1.0,
    threads: int = 100,
    on_progress=None,
) -> dict:
    """
    Escaneia múltiplas portas em paralelo.

    Args:
        host: IP ou domínio alvo
        ports: lista de portas para verificar
        timeout: tempo máximo por porta (segundos)
        threads: número de threads simultâneas
        on_progress: callback(porta_atual, total) para atualizar progresso

    Returns:
        Dicionário com resumo do scan.
    """
    # resolve o host primeiro
    try:
        ip = socket.gethostbyname(host)
    except socket.gaierror:
        return {
            "host": host,
            "ip": None,
            "error": "Não foi possível resolver o host",
            "open_ports": [],
            "duration": 0,
        }

    start = time.time()
    open_ports = []
    completed = 0
    total = len(ports)

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = {
            executor.submit(scan_single_port, ip, port, timeout): port
            for port in ports
        }
        for future in as_completed(futures):
            result = future.result()
            completed += 1
            if on_progress:
                on_progress(completed, total)
            if result["status"] == "open":
                open_ports.append(result)

    duration = time.time() - start
    open_ports.sort(key=lambda x: x["port"])

    return {
        "host": host,
        "ip": ip,
        "error": None,
        "open_ports": open_ports,
        "total_scanned": total,
        "duration": round(duration, 2),
    }