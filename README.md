# 🔍 Port Scanner CLI

Um scanner de portas TCP rápido e simples, escrito em Python puro. Inspirado no Nmap.

## ✨ Features

- ⚡ **Multi-threading** — escaneia até 100 portas em paralelo
- 🎯 **Detecção de serviços** — identifica HTTP, SSH, MySQL e mais de 50 serviços comuns
- 🎨 **Output colorido** — interface CLI bonita com barra de progresso
- 🚀 **Sem dependências** — usa apenas a biblioteca padrão do Python
- 🛠 **Flexível** — escaneia portas específicas, intervalos ou todas

## 🚀 Uso

```bash
# Portas mais comuns (top 50)
python main.py scanme.nmap.org

# Todas as portas (1-65535)
python main.py 192.168.1.1 --all

# Portas específicas
python main.py google.com -p 80,443,8080

# Intervalo de portas
python main.py 10.0.0.1 -r 1-1000

# Personalizar timeout e threads
python main.py exemplo.com -p 80,443 --timeout 0.5 --threads 200
```

## 📦 Instalação

```bash
git clone https://github.com/DavMarinho/port-scanner.git
cd port-scanner
python main.py --help
```

Nenhuma dependência externa — só precisa de Python 3.8+.

## 📂 Estrutura

```
port-scanner/
├── scanner/
│   ├── __init__.py
│   ├── core.py          # Lógica de scan com threading
│   └── services.py      # Mapeamento porta → serviço
├── main.py              # Entrada CLI
├── requirements.txt
└── README.md
```

## ⚠️ Aviso Legal

Esta ferramenta foi criada para fins educacionais e para testes em redes próprias ou com autorização explícita.

**Escanear portas de servidores sem autorização pode ser ilegal** em vários países, incluindo Brasil (Lei nº 12.737/2012). Use com responsabilidade.

Para testar legalmente, use `scanme.nmap.org` — um servidor mantido pelo projeto Nmap exatamente para esse fim.

## 🛠 Stack

- **Linguagem:** Python 3.8+
- **Bibliotecas:** `socket`, `concurrent.futures`, `argparse` (todas padrão)

## 📄 License

MIT