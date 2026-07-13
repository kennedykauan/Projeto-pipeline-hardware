import sqlite3
import time
from datetime import datetime
import psutil

def coletar_e_salvar(cursor, conexao):

    #coleta dos dados em tempo real

    uso_cpu = psutil.cpu_percent(interval=1)
    uso_ram = psutil.virtual_memory().percent

    disco = psutil.disk_usage('/')
    disco_livre = round(disco.free / (1024**3), 2)
    data_hora_atual = datetime.now().strftime('%d/%m/%Y %H:%M:%S')

    comando_sql = """
    INSERT INTO monitor_hardware (data_hora, uso_cpu, uso_ram, disco_livre_gb)
    VALUES (?,?,?,?)
    """
    cursor.execute(comando_sql,(data_hora_atual, uso_cpu, uso_ram, disco_livre))
    conexao.commit()

    print(f"[{data_hora_atual}] Dados salvos -> CPU:{uso_cpu}%, RAM:{uso_ram}%, Espaço livre no disco: {disco_livre}GB")


#conecta o banco de dados se não existir o SQLite cria na hora
conexao = sqlite3.connect('monitor_hardware.db')
cursor = conexao.cursor()

#cria a tabela usando SQL puro se ainda não existir
cursor.execute("""
create table if not exists monitor_hardware (
id INTEGER PRIMARY KEY AUTOINCREMENT,
data_hora TEXT NOT NULL,
uso_cpu REAL NOT NULL,
uso_ram REAL NOT NULL,
disco_livre_gb REAL NOT NULL)
""")
conexao.commit()

print(f'Pipeline de monitoramneto iniciado com sucesso... Pressione CTRL+C para parar. \n')

#loop para rodar a automação a cada 5 segundos
try:
    while True:
        coletar_e_salvar(cursor, conexao)
        time.sleep(5)
except KeyboardInterrupt:
        print('\nPrograma finalizado pelo usuario!')
finally:
        conexao.close()