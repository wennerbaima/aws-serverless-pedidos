# 🛒 # AWS Serverless Pedidos

Sistema serverless para processamento de pedidos utilizando arquitetura orientada a eventos na AWS.

O projeto demonstra integração entre múltiplos serviços AWS utilizando boas práticas de:
- microsserviços
- observabilidade
- processamento assíncrono
- resiliência
- CI/CD automatizado

---

# 🚀 Arquitetura

![Architecture](architecture/aws-architecture.png)

---

# 📌 Visão Geral

Este projeto implementa um fluxo completo de processamento de pedidos utilizando:

- Amazon API Gateway
- AWS Lambda
- Amazon DynamoDB
- Amazon SNS
- Amazon SQS
- Dead Letter Queue (DLQ)
- CloudWatch Logs
- GitHub Actions (CI/CD)

Fluxo principal:

1. Cliente envia pedido via API REST
2. Lambda `salva-pedido` persiste dados no DynamoDB
3. Evento é publicado no SNS
4. SNS distribui mensagem para fila SQS
5. Lambda `processa-pedido` consome e processa mensagens
6. Em caso de falha, mensagens são redirecionadas para DLQ
7. Logs estruturados permitem rastreamento completo da requisição

---

# 🏗️ Arquitetura Event-Driven

```text
Client
   |
API Gateway
   |
Lambda (salva-pedido)
   |
DynamoDB
   |
SNS Topic
   |
SQS Queue
   |
Lambda (processa-pedido)
   |
DLQ
```

---

# ⚙️ Tecnologias Utilizadas

- AWS Lambda
- Amazon API Gateway
- Amazon DynamoDB
- Amazon SNS
- Amazon SQS
- Amazon CloudWatch
- AWS IAM
- GitHub Actions
- Python 3.14

---

# ✨ Funcionalidades

## ✅ Criação de pedidos

Endpoint:
```http
POST /salva-pedido
```

Payload:

```json
{
  "customer": "Wenner",
  "value": 150.00
}
```

---

## ✅ Consulta de pedidos

Endpoint:
```http
GET /lista-pedidos
```

Retorna pedidos armazenados no DynamoDB.

---

## ✅ Persistência serverless

Pedidos são armazenados na tabela DynamoDB:

```text
pedidos
```

---

## ✅ Arquitetura orientada a eventos

Utilização de:
- SNS para fan-out
- SQS para desacoplamento
- processamento assíncrono

---

## ✅ Dead Letter Queue (DLQ)

Mensagens com falha após múltiplas tentativas são enviadas para:

```text
orders-dlq
```

---

## ✅ Observabilidade

Logs estruturados em JSON contendo:
- correlationId
- id
- service
- timestamp
- log level

Exemplo:

```json
{
  "level": "INFO",
  "service": "process-order",
  "message": "Processing order",
  "correlationId": "abc123",
  "id": "xyz789"
}
```

---

## ✅ CI/CD Automatizado

Pipeline GitHub Actions realiza:
- build
- empacotamento
- deploy automático na AWS Lambda

Trigger:
```text
git push
```

---

# 🔄 Pipeline CI/CD

Fluxo automatizado:

```text
Developer Push
      |
GitHub Actions
      |
AWS Lambda Deploy
```

Workflow:

```text
.github/workflows/deploy.yml
```

---

# 📂 Estrutura do Projeto

```text
aws-serverless-pedidos/
│
├── architecture/
│   └── aws-architecture.png
│
├── screenshots/
│   ├── api-gateway.png
│   ├── lambda-salva-pedido.png
│   ├── lambda-processa-pedido.png
│   ├── dynamodb-pedidos.png
│   ├── sqs-queue.png
│   ├── dlq.png
│   ├── cloudwatch-logs.png
│   └── github-actions.png
│
├── lambdas/
│   ├── salva_pedido/
│   │   └── lambda_function.py
│   │
│   ├── processa_pedido/
│   │   └── lambda_function.py
│   │
│   └── lista_pedidos/
│       └── lambda_function.py
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
└── README.md
```

---

# 📸 Screenshots

## API Gateway

![API Gateway](screenshots/api-gateway.png)

---

## Lambda Salva Pedido

![Lambda Create Order](screenshots/lambda-salva-pedido.png)

---

## Lambda Processa Pedido

![Lambda Process Order](screenshots/lambda-processa-pedido.png)

---

## DynamoDB

![DynamoDB](screenshots/dynamodb-pedidos.png)

---

## SQS Queue

![SQS](screenshots/sqs-queue.png)

---

## Dead Letter Queue

![DLQ](screenshots/dlq.png)

---

## CloudWatch Logs

![CloudWatch](screenshots/cloudwatch-logs.png)

---

## GitHub Actions

![GitHub Actions](screenshots/github-actions.png)

---

# 🔐 Segurança

Atualmente o projeto utiliza permissões simplificadas para fins educacionais.

Melhorias futuras:
- princípio do menor privilégio
- autenticação com Cognito
- JWT Authorization
- Secrets Manager

---

# 📈 Próximas Evoluções

- AWS X-Ray
- AWS SAM / Terraform
- Cognito Authentication
- Métricas customizadas
- Dashboard CloudWatch
- Testes automatizados
- Lambda Layers
- Multi-environment deployment

---

# 🎯 Conceitos AWS Demonstrados

- Serverless Architecture
- Event-Driven Architecture
- Asynchronous Processing
- Fan-Out Pattern
- Dead Letter Queue
- Distributed Logging
- CI/CD
- Infrastructure Automation
- Fault Tolerance
- Observability

---

# 👨‍💻 Autor

Wenner Baima Muniz

---

# 📄 Licença

MIT