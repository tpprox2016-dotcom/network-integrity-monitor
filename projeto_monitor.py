import os
import datetime

# Configurações: Alvos Críticos da sua Rede
alvos = ["192.168.254.254", "1.1.1.1", "google.com"]
log_arquivo = "monitor_seguranca.log"

def registrar_evento(mensagem):
    horario = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    com_horario = f"[{horario}] {mensagem}"
    print(com_horario)
    with open(log_arquivo, "a") as f:
        f.write(com_horario + "\n")

registrar_evento("--- INICIANDO MONITORAMENTO DE DISPONIBILIDADE ---")

for host in alvos:
    # Simula uma checagem de integridade de conexão
    status = os.system(f"ping -c 1 {host} > /dev/null 2>&1")
    
    if status == 0:
        registrar_evento(f"INFO: Conexão com {host} está íntegra.")
    else:
        registrar_evento(f"ALERTA CRÍTICO: Falha de comunicação com {host}!")
        # Aqui o profissional automatiza: se falhar, poderia disparar um reset de firewall
        registrar_evento(f"AÇÃO SUGERIDA: Verificar regras do UFW para o destino {host}.")

registrar_evento("--- MONITORAMENTO FINALIZADO ---")
