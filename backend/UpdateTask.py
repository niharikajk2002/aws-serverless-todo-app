import json
import boto3

dynamodb = boto3.resource('dynamodb')
table = dynamodb.Table('Tasks')

def lambda_handler(event, context):
    task_id = event['pathParameters']['taskId']
    body = json.loads(event['body'])
    new_task = body['task']

    table.update_item(
        Key={
            'taskId': task_id
        },
        UpdateExpression='SET task = :task',
        ExpressionAttributeValues={
            ':task': new_task
        }
    )

    return {
        'statusCode': 200,
        'headers': {
            'Access-Control-Allow-Origin': '*',
            'Access-Control-Allow-Headers': '*',
            'Access-Control-Allow-Methods': 'PUT,OPTIONS'
        },
        'body': json.dumps({'message': 'Task updated!'})
    }
