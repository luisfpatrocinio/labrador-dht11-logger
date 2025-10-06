import time
from datetime import datetime
import board
import adafruit_dht

# --- CONFIGURAÇÕES DO PROJETO ---

# Caminho completo para o arquivo de log no cartão SD.
# IMPORTANTE: Garanta que o cartão SD está montado e este caminho é válido!
# Se não for usar um SD, pode salvar na pasta do usuário: "datalogger_dht11.txt"
NOME_ARQUIVO_LOG = "/media/caninos/SDCARD/datalogger_dht11.txt"

# Pino de dados do sensor DHT11. Estamos usando o pino físico 18.
PINO_SENSOR_DHT = board.P18 

# Intervalo entre as leituras (em segundos). 60 = 1 minuto.
INTERVALO_LEITURA_SEGUNDOS = 60

# --- INICIALIZAÇÃO DO SENSOR ---
try:
    # Inicializa o objeto do sensor. Use adafruit_dht.DHT22 se estiver usando esse modelo.
    dht_device = adafruit_dht.DHT11(PINO_SENSOR_DHT)
    print("Sensor DHT11 inicializado com sucesso.")
except Exception as error:
    print(f"Erro fatal ao inicializar o sensor: {error}")
    print("Verifique a conexão do hardware e as permissões de GPIO. Encerrando.")
    exit() # Encerra o script se o sensor não for encontrado

# --- LOOP PRINCIPAL DO DATALOGGER ---
try:
    print("Iniciando o Datalogger...")
    print(f"Os dados serão salvos em '{NOME_ARQUIVO_LOG}' a cada {INTERVALO_LEITURA_SEGUNDOS} segundos.")
    print("Pressione Ctrl+C para parar.")

    while True:
        # Pega o timestamp atual no formato "Ano-Mês-Dia Hora:Minuto:Segundo"
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        try:
            # Tenta ler os dados de temperatura e umidade
            temperatura = dht_device.temperature
            umidade = dht_device.humidity

            # O sensor DHT pode retornar leituras vazias (None). É importante verificar isso.
            if temperatura is not None and umidade is not None:
                # Formata a linha de dados que será salva no arquivo
                linha_dados = f"{timestamp}, Temperatura={temperatura:.1f}C, Umidade={umidade:.1f}%"
                print(f"Gravando: {linha_dados}")

                # Abre o arquivo em modo 'append' (a) para adicionar a nova linha sem apagar as antigas
                with open(NOME_ARQUIVO_LOG, 'a') as arquivo_log:
                    arquivo_log.write(linha_dados + "\n")
            else:
                print(f"{timestamp} - Falha ao obter leitura. Os dados estavam vazios.")

        except RuntimeError as error:
            # Erros de leitura são comuns com o DHT11. O programa deve continuar.
            print(f"{timestamp} - Erro de leitura do sensor: {error.args[0]}")
        
        # Aguarda o tempo definido antes da próxima leitura
        time.sleep(INTERVALO_LEITURA_SEGUNDOS)

except KeyboardInterrupt:
    # Captura o comando Ctrl+C para um encerramento limpo
    print("\nPrograma interrompido pelo usuário.")
except Exception as error:
    # Captura qualquer outro erro inesperado
    print(f"Ocorreu um erro inesperado: {error}")
finally:
    # Este bloco é executado sempre ao final, seja por erro ou interrupção
    dht_device.exit() # Libera os recursos do pino GPIO
    print("Recursos liberados. Datalogger finalizado.")