import boto3
import json
import uuid
from datetime import datetime

comprehend = boto3.client('comprehend')
dynamo = boto3.resource('dynamodb')
table = dynamo.Table('cloudwithiclever-feedback')

CORS = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Allow-Methods': 'POST, OPTIONS',
}

def lambda_handler(event, context):

    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': CORS,
            'body': ''
        }

    try:
        body = json.loads(event['body'])

        name = body['name']
        email = body['email']
        message = body['message'][:5000]

        # Optional rating from frontend
        rating = body.get('rating', 0)

        # Sentiment Analysis
        sentiment = comprehend.detect_sentiment(
            Text=message,
            LanguageCode='en'
        )

        # Entity Extraction
        entities_raw = comprehend.detect_entities(
            Text=message,
            LanguageCode='en'
        )

        entities = [
            {
                'text': e['Text'],
                'type': e['Type']
            }
            for e in entities_raw['Entities'][:10]
        ]

        feedback_id = str(uuid.uuid4())

        item = {
            'feedback_id': feedback_id,
            'name': name,
            'email': email,
            'message': message,
            'rating': rating,
            'sentiment': sentiment['Sentiment'],
            'sentiment_score': str(
                sentiment['SentimentScore'][
                    sentiment['Sentiment'].title()
                ]
            ),
            'entities': entities,

            # Dashboard timestamp
            'createdAt': datetime.utcnow().isoformat()
        }

        table.put_item(Item=item)

        return {
            'statusCode': 200,
            'headers': CORS,
            'body': json.dumps({
                'success': True,
                'id': feedback_id,
                'sentiment': sentiment['Sentiment']
            })
        }

    except Exception as e:

        print(str(e))

        return {
            'statusCode': 500,
            'headers': CORS,
            'body': json.dumps({
                'error': str(e)
            })
        }
