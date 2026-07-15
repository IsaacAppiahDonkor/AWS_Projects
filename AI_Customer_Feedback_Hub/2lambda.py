import boto3
import json
from decimal import Decimal
from collections import Counter
from datetime import datetime

dynamo = boto3.resource('dynamodb')
table = dynamo.Table('cloudwithiclever-feedback')

CORS = {
    'Access-Control-Allow-Origin': '*',
    'Access-Control-Allow-Headers': 'Content-Type',
    'Access-Control-Allow-Methods': 'GET, OPTIONS'
}


# Convert Decimal objects to float for JSON serialization
class DecimalEncoder(json.JSONEncoder):
    def default(self, obj):
        if isinstance(obj, Decimal):
            return float(obj)
        return super().default(obj)


def lambda_handler(event, context):

    # Handle CORS preflight
    if event.get('httpMethod') == 'OPTIONS':
        return {
            'statusCode': 200,
            'headers': CORS,
            'body': ''
        }

    try:

        response = table.scan()
        items = response.get('Items', [])

        total_feedback = len(items)

        sentiments = Counter()
        entities = Counter()

        total_rating = 0
        positive_count = 0

        for item in items:

            # Count sentiments
            sentiment = item.get('sentiment', 'UNKNOWN')
            sentiments[sentiment] += 1

            if sentiment == 'POSITIVE':
                positive_count += 1

            # Calculate ratings
            try:
                rating = int(item.get('rating', 0))
            except (ValueError, TypeError):
                rating = 0

            total_rating += rating

            # Count entities
            for entity in item.get('entities', []):
                entity_text = entity.get('text')

                if entity_text:
                    entities[entity_text] += 1

        # Calculate metrics
        average_rating = round(
            total_rating / total_feedback, 1
        ) if total_feedback > 0 else 0

        positive_percentage = round(
            (positive_count / total_feedback) * 100, 1
        ) if total_feedback > 0 else 0

        top_entities = dict(entities.most_common(10))

        # Format feedback records for dashboard table
        feedback_records = []

        for item in items:

            # Support both old and new timestamp fields
            created_at = (
                item.get('createdAt') or
                item.get('submitted_at')
            )

            # Fallback if timestamp is missing
            if not created_at:
                created_at = datetime.utcnow().isoformat()

            feedback_records.append({
                'name': item.get('name', 'Anonymous'),
                'email': item.get('email', ''),
                'rating': item.get('rating', 0),
                'sentiment': item.get('sentiment', 'UNKNOWN'),
                'message': item.get('message', ''),
                'createdAt': created_at
            })

        # Sort feedback by newest first
        feedback_records.sort(
            key=lambda x: x.get('createdAt', ''),
            reverse=True
        )

        result = {

            'summary': {
                'totalFeedback': total_feedback,
                'averageRating': average_rating,
                'positivePercentage': positive_percentage
            },

            'sentiments': {
                'POSITIVE': sentiments.get('POSITIVE', 0),
                'NEUTRAL': sentiments.get('NEUTRAL', 0),
                'NEGATIVE': sentiments.get('NEGATIVE', 0),
                'MIXED': sentiments.get('MIXED', 0)
            },

            'topEntities': top_entities,

            'feedback': feedback_records
        }

        return {
            'statusCode': 200,
            'headers': CORS,
            'body': json.dumps(
                result,
                cls=DecimalEncoder
            )
        }

    except Exception as e:

        print(f"Error: {str(e)}")

        return {
            'statusCode': 500,
            'headers': CORS,
            'body': json.dumps({
                'error': str(e)
            })
        }
