import boto3
from botocore.exceptions import ClientError

class CustomersTable:
    def __init__(self, region_name="us-east-1", table_name="Customers"):
        self.dynamodb = boto3.resource("dynamodb", region_name=region_name)
        self.table_name = table_name
        # Do not call list_tables() or table.load() on import-time.
        # We'll try to create the table; if it already exists, boto3 will raise ClientError.
        try:
            self.dynamodb.create_table(
                TableName=table_name,
                KeySchema=[{"AttributeName": "customer_id", "KeyType": "HASH"}],
                AttributeDefinitions=[{"AttributeName": "customer_id", "AttributeType": "S"}],
                BillingMode="PAY_PER_REQUEST",
            )
        except ClientError:
            # Table probably exists - just get a reference
            pass
        self.table = self.dynamodb.Table(table_name)
