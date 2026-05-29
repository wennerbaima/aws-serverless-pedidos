# 🛒 # aws-serverless-orders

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

```text
Client
   |
API Gateway
   |
Lambda (create-order)
   |
DynamoDB
   |
SNS Topic
   |
SQS Queue
   |
Lambda (process-order)
   |
DLQ
```

1. Cliente envia pedido via API REST
2. Lambda `create-order` persiste dados no DynamoDB
3. Evento é publicado no SNS
4. SNS distribui mensagem para fila SQS
5. Lambda `process-order` consome e processa mensagens
6. Em caso de falha, mensagens são redirecionadas para DLQ
7. Logs estruturados permitem rastreamento completo da requisição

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
- Python 3.13

---

# ✨ Funcionalidades

## ✅ Arquitetura orientada a eventos

Utilização de:
- SNS para fan-out
- SQS para desacoplamento
- processamento assíncrono

---

## ✅ Persistência serverless

Pedidos são armazenados na tabela DynamoDB:

```text
orders
```

---

## ✅ Dead Letter Queue (DLQ)

Mensagens com falha após múltiplas tentativas são enviadas para:

```text
orders-dlq
```

---

## ✅ Observabilidade

Logs estruturados em JSON contendo:
- log level
- service
- correlationId
- orderId

Exemplo:

```json
{
  "level": "INFO",
  "service": "process-order",
  "message": "Processing order",
  "correlationId": "abc123",
  "orderId": "xyz789"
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
aws-serverless-orders/
│
├── .github/
│   └── workflows/
│       └── deploy.yml
│
├── architecture/
│   └── aws-architecture.png
│
│
├── lambdas/
│   ├── create_order/
│   │   └── lambda_function.py
│   │
│   ├── process_order/
│   │   └── lambda_function.py
│   │
│   └── get_orders/
│       └── lambda_function.py
│
├── screenshots/
│   ├── api-gateway.png
│   ├── lambda-create-order.png
│   ├── lambda-process-order.png
│   ├── dynamodb.png
│   └── cloudwatch.png
│
└── README.md
```

---

# ✨ Endpoints

## ✅ Criar Pedido

Endpoint:
```http
POST /create-order
```

Payload:

```json
{
  "customer": "Wenner",
  "value": 100.00
}
```

---

## ✅ Listar Pedidos

Endpoint:
```http
GET /get-orders
```

Resposta:

```json
[
  {
    "customer": "Wenner",
    "value": 100.00
  },
  {
    "customer": "Wenner2",
    "value": 200.00
  }
]
```

---

# 📸 Screenshots

## API Gateway

![API Gateway](screenshots/api-gateway.png)

---

## Lambda Create Order

![Lambda Create Order](screenshots/lambda-create-order.png)

---

## Lambda Process Order

![Lambda Process Order](screenshots/lambda-process-order.png)

---

## DynamoDB

![DynamoDB](screenshots/dynamodb.png)

---

## CloudWatch Logs

![CloudWatch](screenshots/cloudwatch.png)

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