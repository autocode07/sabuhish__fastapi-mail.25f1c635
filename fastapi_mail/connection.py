import aiosmtplib
from pydantic import BaseSettings as Settings

from fastapi_mail.config import ConnectionConfig
from fastapi_mail.errors import ConnectionErrors, PydanticClassRequired


class Connection:
    """
    Manages Connection to provided email service with its credentials
    """

    def __init__(self, settings: ConnectionConfig):
        """TODO: Implement this function"""
        self.settings = settings

    async def __aenter__(self):
        await self._configure_connection()
        return self

    async def __aexit__(self, exc_type, exc, tb):
        if not self.settings.get('SUPPRESS_SEND'):
            await self.session.quit()

    async def _configure_connection(self):
        try:
            self.session = aiosmtplib.SMTP(hostname=self.settings.get(
                'MAIL_SERVER'), port=self.settings.get('MAIL_PORT'),
                use_tls=self.settings.get('MAIL_SSL'), start_tls=self.
                settings.get('MAIL_TLS'), validate_certs=self.settings.get(
                'VALIDATE_CERTS'))
            if not self.settings.get('SUPPRESS_SEND'):
                await self.session.connect()
                if self.settings.get('USE_CREDENTIALS'):
                    await self.session.login(self.settings.get(
                        'MAIL_USERNAME'), self.settings.get('MAIL_PASSWORD'))
        except Exception as error:
            raise ConnectionErrors(
                f'Exception raised {error}, check your credentials or email service configuration'
                )
