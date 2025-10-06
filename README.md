# Datalogger com Placa Labrador 32

Este repositório contém o código-fonte de um datalogger simples, desenvolvido para a placa **Caninos Loucos Labrador 32**, como parte de uma atividade acadêmica. O sistema utiliza um sensor **DHT11** para coletar dados de temperatura e umidade e os armazena em um arquivo de texto.

---

## Hardware Necessário

- Placa Labrador 32
- Sensor de Temperatura e Umidade DHT11
- Protoboard e Jumpers

## Conexão do Hardware

| Pino do DHT11 | Pino Físico da Labrador |
| :------------ | :---------------------: |
| **VCC (+)**   |       Pino 2 (5V)       |
| **DATA**      |    Pino 18 (GPIOC6)     |
| **GND (-)**   |      Pino 6 (GND)       |

---

## Configuração e Execução

1.  **Pré-requisitos:** Certifique-se de que o Python 3, pip e as dependências do sistema estejam instalados conforme a documentação da placa.

2.  **Crie um Ambiente Virtual:**

    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```

3.  **Instale as Bibliotecas:**

    ```bash
    pip install adafruit-blinka
    pip install adafruit-circuitpython-dht
    ```

4.  **Ajuste as Permissões do GPIO:**

    ```bash
    sudo chown caninos /dev/gpiochip*
    sudo chmod g+rw /dev/gpiochip*
    ```

5.  **Execute o Datalogger:**
    ```bash
    python3 datalogger.py
    ```
    O script começará a coletar dados e a salvá-los no arquivo `sensor_data.txt`. Para parar, pressione `Ctrl + C`.

---

## Saída do Programa

O arquivo `sensor_data.txt` gerado terá o seguinte formato:

```
2023-10-27 15:00:00, Temperatura=25.0C, Umidade=60%
2023-10-27 15:01:00, Temperatura=25.1C, Umidade=61%
```
