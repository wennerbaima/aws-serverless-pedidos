import json
import boto3
from decimal import Decimal

dynamodb = boto3.resource('dynamodb')

table = dynamodb.Table('orders')

class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)
        return super(DecimalEncoder, self).default(obj)

def lambda_handler(event, context):

    response = table.scan()

    items = response['Items']

    return {
        'statusCode': 200,
        'body': json.dumps(items, cls=DecimalEncoder)
    }