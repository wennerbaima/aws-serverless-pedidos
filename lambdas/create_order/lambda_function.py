import json
import boto3
import uuid
from decimal import Decimal
from datetime import datetime

sns = boto3.client('sns')
dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('orders')

TOPIC_ARN = 'arn:aws:sns:us-east-1:616343582584:order-events'

def log(message):
    print(json.dumps(message))

def lambda_handler(event, context):

    body = json.loads(event['body'])
    customer = body['customer']
    value = Decimal(str(body['value']))

    correlation_id = str(uuid.uuid4())

    order = {
        'orderId': str(uuid.uuid4()),
        'customer': customer,
        'value': value,
        'createdAt': datetime.utcnow().isoformat(),
        'correlationId': correlation_id
    }

    log({
        'level': 'INFO',
        'service': 'create-order',
        'message': 'Criando pedido',
        'correlationId': correlation_id,
        'orderId': order['orderId']
    })

    table.put_item(Item=order)

    event_message = {
        'orderId': order['orderId'],
        'customer': customer,
        'value': float(value),
        'correlationId': correlation_id
    }
    sns.publish(
        TopicArn=TOPIC_ARN,
        Message=json.dumps(event_message)
    )

    log({
        'level': 'INFO',
        'service': 'create-order',
        'message': 'Evento publicado',
        'correlationId': correlation_id,
        'orderId': order['orderId']
    })
    
    return {
        'statusCode': 201,
        'body': json.dumps({
            'message': 'Pedido criado',
            'pedido': event_message
        })
    }