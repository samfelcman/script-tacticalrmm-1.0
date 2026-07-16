import os
import platform
import shutil
import subprocess
from datetime import datetime

LOG_FILE = "automation_log.txt"

def log(message):
    with open(LOG_FILE, "a") as f:
        f.write(f"{datetime.now()} - {message}\n")
    print(message)

def get_os():
    return platform.system()

def update_system():
    os_type = get_os()
    
    try:
        if os_type == "Windows":
            log("Iniciando atualização do Windows...")
            subprocess.run(["powershell", "Install-Module PSWindowsUpdate -Force"], shell=True)
            subprocess.run(["powershell", "Get-WindowsUpdate -Install -AcceptAll -AutoReboot"], shell=True)
        
        elif os_type == "Linux":
            log("Iniciando atualização no Linux...")
            subprocess.run(["sudo", "apt", "update"])
            subprocess.run(["sudo", "apt", "upgrade", "-y"])
        
        else:
            log("Sistema não suportado para atualização.")
    
    except Exception as e:
        log(f"Erro na atualização: {e}")

def clean_temp():
    os_type = get_os()

    try:
        if os_type == "Windows":
            temp_path = os.environ.get('TEMP')
        else:
            temp_path = "/tmp"

        log(f"Limpando arquivos temporários em {temp_path}...")

        for root, dirs, files in os.walk(temp_path):
            for name in files:
                try:
                    os.remove(os.path.join(root, name))
                except:
                    pass

        log("Limpeza concluída.")
    
    except Exception as e:
        log(f"Erro na limpeza: {e}")

def check_disk():
    total, used, free = shutil.disk_usage("/")
    
    log(f"Disco Total: {total // (2**30)} GB")
    log(f"Usado: {used // (2**30)} GB")
    log(f"Livre: {free // (2**30)} GB")

    if free < 5 * (2**30):  # menos de 5GB
        log("ALERTA: Pouco espaço em disco!")

def main():
    log("=== Início da automação ===")

    update_system()
    clean_temp()
    check_disk()

    log("=== Fim da automação ===")

if __name__ == "__main__":
    main()