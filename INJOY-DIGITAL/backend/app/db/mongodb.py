"""Conexão com o MongoDB e inicialização do Beanie (cria os índices automaticamente)."""

import logging

from beanie import init_beanie
from pymongo import AsyncMongoClient

from app.core.config import settings
from app.models import DOCUMENT_MODELS

logger = logging.getLogger("injoy.db")


def _use_custom_dns(servers: str) -> None:
    """Faz o endereço mongodb+srv:// ser resolvido por outro DNS (ex.: Google/Cloudflare).

    Útil quando o DNS do roteador ou da operadora não responde à consulta do Atlas.
    Afeta só as consultas de DNS deste programa; não muda nada no Windows.
    """
    nameservers = [s.strip() for s in servers.split(",") if s.strip()]
    if not nameservers:
        return
    import dns.asyncresolver
    import dns.resolver

    sync_resolver = dns.resolver.Resolver(configure=False)
    sync_resolver.nameservers = nameservers
    dns.resolver.default_resolver = sync_resolver

    async_resolver = dns.asyncresolver.Resolver(configure=False)
    async_resolver.nameservers = nameservers
    dns.asyncresolver.default_resolver = async_resolver
    logger.info("MongoDB: usando o DNS %s para achar o banco", ", ".join(nameservers))


async def connect_to_mongo() -> AsyncMongoClient:
    if settings.mongodb_dns:
        _use_custom_dns(settings.mongodb_dns)
    client: AsyncMongoClient = AsyncMongoClient(settings.mongodb_url, tz_aware=True)
    await init_beanie(
        database=client[settings.mongodb_db],
        document_models=DOCUMENT_MODELS,
    )
    return client
