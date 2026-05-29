import json

def log(message):
    print(json.dumps(message))

def lambda_handler(event, context):

    for record in event['Records']:
        
        body = json.loads(record['body'])
        
        sns_message = json.loads(body['Message'])

        correlation_id = sns_message['correlationId']

        log({
            'level': 'INFO',
            'service': 'process-order',
            'message': 'Processando pedido',
            'correlationId': correlation_id,
            'orderId': sns_message['orderId']
        })

    return {
        'statusCode': 200
    }