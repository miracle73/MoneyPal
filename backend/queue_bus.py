"""SQS-backed agent message bus with in-memory fallback."""
import os
import json
import logging
from collections import deque

log = logging.getLogger("moneypal.bus")
SQS_URL = os.getenv("SQS_QUEUE_URL", "")
_local_queue: deque = deque()
_sqs = None


def _client():
    global _sqs
    if _sqs is None and SQS_URL:
        import boto3
        _sqs = boto3.client("sqs", region_name=os.getenv("AWS_REGION", "us-east-1"))
    return _sqs


def publish(from_agent: str, to_agent: str, payload: dict) -> None:
    msg = {"from": from_agent, "to": to_agent, "payload": payload}
    body = json.dumps(msg)
    client = _client()
    if client:
        try:
            client.send_message(QueueUrl=SQS_URL, MessageBody=body)
            return
        except Exception as e:
            log.warning("SQS publish failed, using in-memory fallback: %s", e)
    _local_queue.append(msg)


def drain() -> list[dict]:
    out = list(_local_queue)
    _local_queue.clear()
    return out
