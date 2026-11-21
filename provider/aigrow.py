import logging

from dify_plugin import ModelProvider
from dify_plugin.entities.model import ModelType
from dify_plugin.errors.model import CredentialsValidateFailedError

logger = logging.getLogger(__name__)

# The smallest model on the list keeps the credential check light.
VALIDATION_MODEL = "claude-haiku-5.5"


class AigrowProvider(ModelProvider):
    def validate_provider_credentials(self, credentials: dict) -> None:
        try:
            model_instance = self.get_model_instance(ModelType.LLM)
            model_instance.validate_credentials(model=VALIDATION_MODEL, credentials=credentials)
        except CredentialsValidateFailedError:
            raise
        except Exception:
            logger.exception("%s credentials validate failed", self.get_provider_schema().provider)
            raise
