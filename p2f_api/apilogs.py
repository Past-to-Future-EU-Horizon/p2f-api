import logging

import json
import sys
from datetime import datetime, timezone
from email import policy
from email.parser import Parser
from email.utils import getaddresses

logging.basicConfig(level=logging.DEBUG)
logger = logging.getLogger(__name__)


class FA:  # function annotations
    def __init__(self):
        # run level
        self.web = "🕸️"
        self.service = "🚌"
        self.data = "💾"
        self.background = "🌄"
        # CRUD operation
        self.get = "🔎"
        self.list = "📃"
        self.create = "🆕"
        self.update = "✏️"
        self.delete = "🗑️"
        self.assign = "↔️"
        self.remove = "🔙"
        # Other
        self.auth = "🔐"
        self.migration = "🌀"
        self.other = "⭕"

fa = FA()

class RecipientFilter(logging.Filter):
    def __init__(self, email_address):
        self.email_address = email_address

    def filter(self, record):
        message = record.getMessage()
        return JsonLinesFormatter.is_message_for_email(message, self.email_address)

class JsonLinesFormatter(logging.Formatter):
    def __init__(self):
        super().__init__()
        self.standard_fields = set(
            logging.makeLogRecord({}).__dict__
        ) | {"message", "asctime"}

    @staticmethod
    def is_message_for_email(message, email_address):
        parsed_message = Parser(policy=policy.default).parsestr(message)

        recipients = getaddresses(
            parsed_message.get_all("To", [])
        )

        return any(
            address.casefold() == email_address.casefold()
            for _, address in recipients
        )

    def format(self, record):
        event = {
            "timestamp": datetime.fromtimestamp(
                record.created, tz=timezone.utc
            ).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
        }

        event.update({
            key: value
            for key, value in record.__dict__.items()
            if key not in self.standard_fields
        })

        if record.exc_info:
            event["exception"] = self.formatException(record.exc_info)

        return json.dumps(event, default=str, ensure_ascii=False)

console_handler = logging.StreamHandler(sys.stdout)
console_handler.setFormatter(JsonLinesFormatter())


logging.basicConfig(
    level=logging.DEBUG,
    handlers=[console_handler],
    force=True,
)

logger = logging.getLogger(__name__)