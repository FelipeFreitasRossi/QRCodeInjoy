"""Troca só a foto de capa ("Seja bem-vindo") pela de scripts/seed_data.py.

Não mexe em lanches, preços, mesas nem em nada do painel.
Baixa a foto em alta (2400 px), salva em uploads/ e copia para o banco (Render).

Uso (com o .env apontando para o banco da hospedagem):
    python -m scripts.update_hero
"""

import asyncio

from app.db.mongodb import connect_to_mongo
from app.services import media_service
from scripts.seed import seed_hero
from scripts.seed_data import HERO_FILE


async def main() -> None:
    if not seed_hero(replace=True):
        print("Não foi possível baixar a foto. Confira a internet e tente de novo.")
        return
    client = await connect_to_mongo()
    try:
        await media_service.persist(HERO_FILE)
        print(f"Pronto: capa salva no banco como /uploads/{HERO_FILE}")
    finally:
        await client.close()


if __name__ == "__main__":
    asyncio.run(main())
