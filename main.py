"""
Port Scanner CLI
================
Ferramenta para escanear portas TCP de um host.

Uso:
    python main.py <host>                      # escaneia portas comuns
    python main.py <host> --all                # escaneia todas (1-65535)
    python main.py <host> -p 80,443,8080       # portas específicas
    python main.py <host> -r 1-1000            # intervalo de portas
"""

import argparse
import sys
import time
from scanner import scan_ports
from scanner.services import TOP_PORTS

# ── Cores ANSI ─────────────────────────────────────────────────────
class C:
    RESET = "\033[0m"
    BOLD = "\033[1m"
    DIM = "\033[2m"
    RED = "\033[31m"
    GREEN = "\033[32m"
    YELLOW = "\033[33m"
    BLUE = "\033[34m"
    MAGENTA = "\033[35m"
    CYAN = "\033[36m"


def banner():
    print(f"""{C.CYAN}{C.BOLD}
╔════════════════════════════════════════════════╗
║          🔍  PORT SCANNER CLI v1.0             ║
║          Por Davi Marinho                      ║
╚════════════════════════════════════════════════╝
{C.RESET}""")


def parse_ports(args) -> list:
    """Converte argumentos em uma lista de portas."""
    if args.all:
        return list(range(1, 65536))
    if args.ports:
        try:
            return [int(p.strip()) for p in args.ports.split(",")]
        except ValueError:
            print(f"{C.RED}Erro: formato inválido em --ports{C.RESET}")
            sys.exit(1)
    if args.range:
        try:
            start, end = map(int, args.range.split("-"))
            return list(range(start, end + 1))
        except ValueError:
            print(f"{C.RED}Erro: formato inválido em --range (use 1-1000){C.RESET}")
            sys.exit(1)
    return TOP_PORTS


def print_progress(current: int, total: int):
    """Barra de progresso no terminal."""
    pct = current / total
    bar_width = 30
    filled = int(bar_width * pct)
    bar = "█" * filled + "░" * (bar_width - filled)
    sys.stdout.write(f"\r{C.CYAN}[{bar}] {current}/{total} ({pct*100:.0f}%){C.RESET}")
    sys.stdout.flush()


def print_results(result: dict):
    """Exibe o resultado formatado."""
    print("\n")
    if result["error"]:
        print(f"{C.RED}❌ {result['error']}{C.RESET}\n")
        return

    print(f"{C.BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{C.RESET}")
    print(f"{C.BOLD}📊 Resultado do Scan{C.RESET}")
    print(f"{C.BOLD}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━{C.RESET}")
    print(f"  Host:           {C.CYAN}{result['host']}{C.RESET}")
    print(f"  IP:             {C.CYAN}{result['ip']}{C.RESET}")
    print(f"  Portas testadas: {C.CYAN}{result['total_scanned']}{C.RESET}")
    print(f"  Tempo:          {C.CYAN}{result['duration']}s{C.RESET}")
    print(f"  Portas abertas: {C.GREEN if result['open_ports'] else C.YELLOW}{len(result['open_ports'])}{C.RESET}")
    print()

    if not result["open_ports"]:
        print(f"{C.YELLOW}⚠️  Nenhuma porta aberta encontrada.{C.RESET}\n")
        return

    print(f"{C.BOLD}{'PORTA':<8} {'STATUS':<12} {'SERVIÇO'}{C.RESET}")
    print(f"{C.DIM}{'─' * 50}{C.RESET}")
    for p in result["open_ports"]:
        port_str = f"{p['port']:<8}"
        status_str = f"{C.GREEN}● ABERTA{C.RESET}    "
        service_str = f"{C.MAGENTA}{p['service']}{C.RESET}"
        print(f"{port_str} {status_str} {service_str}")
    print()


def main():
    parser = argparse.ArgumentParser(
        description="Scanner de portas TCP",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Exemplos:
  python main.py scanme.nmap.org
  python main.py 192.168.1.1 --all
  python main.py google.com -p 80,443,8080
  python main.py 10.0.0.1 -r 1-1000
        """,
    )
    parser.add_argument("host", help="IP ou domínio alvo")
    parser.add_argument("--all", action="store_true", help="Escaneia todas as portas (1-65535)")
    parser.add_argument("-p", "--ports", help="Portas separadas por vírgula (ex: 80,443)")
    parser.add_argument("-r", "--range", help="Intervalo de portas (ex: 1-1000)")
    parser.add_argument("-t", "--timeout", type=float, default=1.0, help="Timeout por porta (padrão: 1.0s)")
    parser.add_argument("--threads", type=int, default=100, help="Threads simultâneas (padrão: 100)")

    args = parser.parse_args()

    banner()

    ports = parse_ports(args)

    print(f"{C.BOLD}🎯 Alvo:{C.RESET}     {args.host}")
    print(f"{C.BOLD}📡 Portas:{C.RESET}   {len(ports)} portas")
    print(f"{C.BOLD}⚡ Threads:{C.RESET}  {args.threads}")
    print(f"{C.BOLD}⏱️  Timeout:{C.RESET}  {args.timeout}s")
    print()
    print(f"{C.YELLOW}⚠️  Escaneie apenas servidores próprios ou com autorização.{C.RESET}\n")

    try:
        result = scan_ports(
            host=args.host,
            ports=ports,
            timeout=args.timeout,
            threads=args.threads,
            on_progress=print_progress,
        )
        print_results(result)
    except KeyboardInterrupt:
        print(f"\n\n{C.YELLOW}⚠️  Scan interrompido pelo usuário.{C.RESET}\n")
        sys.exit(1)
    except Exception as e:
        print(f"\n{C.RED}❌ Erro: {e}{C.RESET}\n")
        sys.exit(1)


if __name__ == "__main__":
    main()