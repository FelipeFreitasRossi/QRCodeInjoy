"""Dados de EXEMPLO para desenvolvimento e demonstração.

Não é o cardápio oficial da Injoy: nomes, descrições e PREÇOS são ilustrativos.
Antes de colocar no ar para os clientes, confira tudo com a Injoy e ajuste pelo
painel administrativo (Produtos e Categorias). Preços em centavos.

"photo" é o número de uma foto ilustrativa do banco de imagens gratuito Pexels
(pexels.com). O seed baixa e otimiza a foto. Troque pelas fotos reais dos lanches
da Injoy assim que possível (pelo painel; o seed não sobrescreve fotos do painel).
"""

# Foto de capa do cardápio: hambúrgueres artesanais numa tábua, fundo escuro.
# Horizontal e em alta resolução (5184 x 3456), para ficar nítida também no computador.
HERO_PHOTO = 4315148
HERO_FILE = "site/capa-lanches.webp"  # nome novo = o navegador não mostra a capa antiga guardada

TABLE_COUNT = 12

# Foto de cada SEÇÃO do cardápio (aparece no canto da seção, com degradê).
CATEGORY_PHOTOS = {
    "lanches-artesanais": 5374420,
    "smash-burgers": 16962445,
    "frango-e-veggie": 13573664,
    "porcoes": 33469312,
    "bebidas": 27551844,
    "shakes-e-sobremesas": 6463660,
}

CATEGORIES = [
    {
        "name": "Lanches artesanais",
        "slug": "lanches-artesanais",
        "description": "Blend da casa de 180 g, pão brioche selado na manteiga e molhos feitos aqui.",
        "products": [
            {
                "name": "Injoy Clássico",
                "photo": 4253700,
                "description": "Blend de 180 g, queijo prato derretido, alface americana, tomate e maionese da casa no brioche.",
                "price_cents": 3290,
                "featured": True,
                "ingredients": ["Pão brioche", "Blend bovino 180 g", "Queijo prato", "Alface", "Tomate", "Maionese da casa"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
            {
                "name": "Injoy Bacon",
                "photo": 3826320,
                "description": "Blend de 180 g, cheddar, bacon crocante em fatias e barbecue artesanal.",
                "price_cents": 3690,
                "featured": True,
                "ingredients": ["Pão brioche", "Blend bovino 180 g", "Cheddar", "Bacon", "Molho barbecue"],
                "allergens": ["Glúten", "Lactose"],
            },
            {
                "name": "Cheddar Melt",
                "photo": 8162589,
                "description": "Blend de 180 g coberto com creme de cheddar e cebola na chapa.",
                "price_cents": 3490,
                "ingredients": ["Pão brioche", "Blend bovino 180 g", "Creme de cheddar", "Cebola na chapa"],
                "allergens": ["Glúten", "Lactose"],
            },
            {
                "name": "Cebola Caramelizada",
                "photo": 11462997,
                "description": "Blend de 180 g, queijo provolone, cebola caramelizada no açúcar mascavo e rúcula.",
                "price_cents": 3590,
                "ingredients": ["Pão australiano", "Blend bovino 180 g", "Provolone", "Cebola caramelizada", "Rúcula"],
                "allergens": ["Glúten", "Lactose"],
            },
            {
                "name": "Injoy Monstro",
                "photo": 10761390,
                "description": "Dois blends de 180 g, duplo cheddar, bacon, alface, tomate e molho especial. Para quem chega com fome.",
                "price_cents": 4890,
                "featured": True,
                "ingredients": ["Pão brioche", "2 blends bovinos 180 g", "Cheddar duplo", "Bacon", "Alface", "Tomate", "Molho especial"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
        ],
    },
    {
        "name": "Smash burgers",
        "slug": "smash-burgers",
        "description": "Carne prensada na chapa bem quente: bordas crocantes e muito sabor.",
        "products": [
            {
                "name": "Smash Simples",
                "photo": 38673834,
                "description": "Um smash de 90 g, queijo americano, cebola picada e picles no pão de batata.",
                "price_cents": 2490,
                "ingredients": ["Pão de batata", "Smash bovino 90 g", "Queijo americano", "Cebola", "Picles"],
                "allergens": ["Glúten", "Lactose"],
            },
            {
                "name": "Smash Duplo",
                "photo": 16962452,
                "description": "Dois smashes de 90 g, queijo americano em dobro e molho da casa.",
                "price_cents": 2990,
                "featured": True,
                "ingredients": ["Pão de batata", "2 smashes bovinos 90 g", "Queijo americano", "Molho da casa"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
            {
                "name": "Smash Jalapeño",
                "photo": 35991523,
                "description": "Dois smashes, cheddar, jalapeño e maionese de pimenta. Picância média.",
                "price_cents": 3190,
                "ingredients": ["Pão de batata", "2 smashes bovinos 90 g", "Cheddar", "Jalapeño", "Maionese de pimenta"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
        ],
    },
    {
        "name": "Frango e veggie",
        "slug": "frango-e-veggie",
        "description": "Opções além da carne bovina, com o mesmo capricho.",
        "products": [
            {
                "name": "Crispy Chicken",
                "photo": 9975765,
                "description": "Sobrecoxa empanada crocante, alface, picles e maionese de ervas.",
                "price_cents": 3190,
                "ingredients": ["Pão brioche", "Frango empanado", "Alface", "Picles", "Maionese de ervas"],
                "allergens": ["Glúten", "Ovo"],
            },
            {
                "name": "Chicken Cheddar",
                "photo": 34395938,
                "description": "Frango empanado, creme de cheddar, alface e ketchup da casa.",
                "price_cents": 3290,
                "ingredients": ["Pão brioche", "Frango empanado", "Creme de cheddar", "Alface", "Ketchup"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
            {
                "name": "Veggie da Casa",
                "photo": 5639459,
                "description": "Hambúrguer de grão-de-bico e legumes, queijo, alface, tomate e molho de iogurte.",
                "price_cents": 2990,
                "ingredients": ["Pão integral", "Hambúrguer de grão-de-bico", "Queijo", "Alface", "Tomate", "Molho de iogurte"],
                "allergens": ["Glúten", "Lactose"],
            },
        ],
    },
    {
        "name": "Porções",
        "slug": "porcoes",
        "description": "Para acompanhar ou dividir com a mesa.",
        "products": [
            {
                "name": "Batata frita",
                "photo": 5779487,
                "description": "Batata crocante com sal e alecrim. Acompanha maionese da casa.",
                "price_cents": 1890,
                "ingredients": ["Batata", "Sal", "Alecrim", "Maionese da casa"],
                "allergens": ["Ovo"],
            },
            {
                "name": "Batata com cheddar e bacon",
                "photo": 39034206,
                "description": "Batata frita coberta com creme de cheddar e bacon em cubos.",
                "price_cents": 2690,
                "ingredients": ["Batata", "Creme de cheddar", "Bacon"],
                "allergens": ["Lactose"],
            },
            {
                "name": "Onion rings",
                "photo": 40646661,
                "description": "Anéis de cebola empanados, sequinhos, com molho barbecue.",
                "price_cents": 2290,
                "featured": True,
                "ingredients": ["Cebola", "Empanado", "Molho barbecue"],
                "allergens": ["Glúten", "Ovo"],
            },
        ],
    },
    {
        "name": "Bebidas",
        "slug": "bebidas",
        "description": "Bem geladas.",
        "products": [
            {
                "name": "Refrigerante lata",
                "photo": 6920721,
                "description": "350 ml. Consulte os sabores disponíveis.",
                "price_cents": 690,
                "ingredients": [],
                "allergens": [],
            },
            {
                "name": "Limonada suíça",
                "photo": 33107433,
                "description": "Limão batido com gelo e leite condensado. 400 ml.",
                "price_cents": 1290,
                "ingredients": ["Limão", "Leite condensado", "Gelo"],
                "allergens": ["Lactose"],
            },
            {
                "name": "Suco natural",
                "photo": 5511227,
                "description": "Laranja, abacaxi com hortelã ou maracujá. 400 ml.",
                "price_cents": 1190,
                "ingredients": [],
                "allergens": [],
            },
            {
                "name": "Água mineral",
                "photo": 4667185,
                "description": "Com ou sem gás. 500 ml.",
                "price_cents": 490,
                "ingredients": [],
                "allergens": [],
            },
        ],
    },
    {
        "name": "Shakes e sobremesas",
        "slug": "shakes-e-sobremesas",
        "description": "Para fechar com chave de ouro.",
        "products": [
            {
                "name": "Milkshake de chocolate",
                "photo": 32469289,
                "description": "Sorvete de chocolate batido com leite, chantilly e calda. 400 ml.",
                "price_cents": 1990,
                "featured": True,
                "ingredients": ["Sorvete de chocolate", "Leite", "Chantilly", "Calda de chocolate"],
                "allergens": ["Lactose"],
            },
            {
                "name": "Milkshake de morango",
                "photo": 10066812,
                "description": "Sorvete de creme com morangos, chantilly e calda de morango. 400 ml.",
                "price_cents": 1990,
                "ingredients": ["Sorvete de creme", "Morango", "Leite", "Chantilly"],
                "allergens": ["Lactose"],
            },
            {
                "name": "Brownie da casa",
                "photo": 15106329,
                "description": "Brownie de chocolate meio amargo, casquinha crocante e centro molhadinho.",
                "price_cents": 1490,
                "ingredients": ["Chocolate meio amargo", "Manteiga", "Ovos", "Farinha", "Açúcar"],
                "allergens": ["Glúten", "Lactose", "Ovo"],
            },
        ],
    },
]
