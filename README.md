# Coletânea de Exercícios em Sistemas Distribuídos

Este repositório contém implementações práticas de conceitos fundamentais de Arquitetura de Sistemas Distribuídos, variando de Middlewares clássicos (CORBA) a tecnologias modernas de coordenação e mensageria (Etcd, RabbitMQ, Flask).

## 📋 Índice

1.  Middleware CORBA (C++)
2.  Web Services REST (Python/Flask)
3.  Coordenação Distribuída (Etcd)
4.  Mensageria e Grafos (RabbitMQ)
5.  Votação e Tolerância a Falhas (Pyro5)

-----

## 1\. Sistema de Logger Distribuído (CORBA)

Implementação de um sistema Cliente/Servidor utilizando o padrão CORBA (Common Object Request Broker Architecture) com C++ e TAO ORB. O servidor gerencia logs centralizados enviados por clientes remotos.

  * **Autores:** Renan Belem Biavati; Vitoria Izabel Mendes Pinto.
  * **Arquivos:**
      * `Logger.idl`: Definição da interface IDL contendo a struct `LogData` e interface `LogServer`.
      * `LoggerI.cpp`: Implementação do esqueleto do servidor (Skeleton). Exibe logs baseados na flag `verbose`.
      * `LoggerI_.cpp`: Versão alternativa da implementação do servidor incluindo contador de requisições (`count_`).
      * `Client.cpp`: (Antigo `Logger_.idl`) Código do cliente que inicializa o ORB, conecta via IOR e invoca o método `log()`.
      * `T1 - Logger.docx`: Enunciado original do exercício.

**Requisitos:**

  * Compilador C++
  * Biblioteca ACE/TAO
  * Comando para gerar stubs: `tao_idl -Gstl -GI Logger.idl`.

-----

## 2\. Web Services Bancários (REST)

Exemplos de APIs RESTful para operações bancárias simples, demonstrando diferentes abordagens de passagem de parâmetros e verbos HTTP.

  * **Arquivos:**
      * `ContaSimples.py`: API básica onde os parâmetros (valor de depósito/saque) são passados diretamente na URL (ex: `/contas/1234-5/deposito/100.0`).
      * `ContaSimpParam.py`: API mais robusta que utiliza o corpo da requisição (JSON) e suporta verbos `POST` e `PATCH` para operações de saque e depósito.

**Requisitos:**

  * Python 3
  * Bibliotecas: `flask`, `flask_restful`

-----

## 3\. Coordenação e Sincronização (Etcd)

Implementação de uma **Barreira Distribuída**. O sistema coordena múltiplos processos, fazendo-os esperar até que um número específico de tarefas seja registrado antes de prosseguir.

  * **Arquivos:**
      * `barreira.py`: Script que utiliza travas (`lock`) e chaves distribuídas para sincronizar a execução de processos.
      * `Preparação TDE_ etcd.docx`: Documentação de apoio sobre comandos `etcdctl` e conceitos de consistência forte.

**Requisitos:**

  * Servidor Etcd rodando.
  * Biblioteca Python: `etcd3`.

-----

## 4\. Mensageria e Algoritmos em Grafo (RabbitMQ)

Exercícios focados em troca de mensagens assíncronas utilizando o protocolo AMQP.

  * **Arquivos:**
      * `t2pp.py`: Implementação de um algoritmo de travessia de grafo/token ring. Os nós possuem estados (`OCIOSO`, `VISITADO`, `OK`) e trocam mensagens (`Token`, `Return`, `Backedge`) via filas nomeadas.
      * `logger-fanout.py`: Exemplo de produtor de logs que utiliza uma exchange do tipo `fanout` para transmitir mensagens de debug/status para múltiplas filas simultaneamente.

**Requisitos:**

  * Servidor RabbitMQ.
  * Biblioteca Python: `pika`.

-----

## 5\. Votação Distribuída (Pyro5)

Implementação de um **Voter** (Votador) para sistemas tolerantes a falhas. O componente aguarda um número esperado de mensagens (`ve`) dentro de um tempo limite (`to`) e decide o resultado por maioria (consenso).

  * **Arquivos:**
      * `voter.py`: Classe `Voter` exposta via Pyro5 que coleta mensagens e produz um veredito baseado na contagem de respostas idênticas.

**Requisitos:**

  * Python 3
  * Biblioteca: `Pyro5`
  * Name Server do Pyro iniciado (`pyro5-ns`).

-----

### Como Executar (Geral)

Para os projetos em Python, recomenda-se criar um ambiente virtual e instalar as dependências:

```bash
python3 -m venv venv
source venv/bin/activate
pip install flask flask-restful pika etcd3 Pyro5
```

Para o projeto em C++ (CORBA), certifique-se de que as variáveis de ambiente do TAO/ACE estão configuradas corretamente no seu `Makefile` ou terminal.
