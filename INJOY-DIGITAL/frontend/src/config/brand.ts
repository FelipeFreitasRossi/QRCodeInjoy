// Informações da marca usadas na interface. Ajuste aqui, sem mexer nos componentes.
// Campos vazios ('' ou []) simplesmente não aparecem no site.

export const brand = {
  name: 'Injoy',
  city: 'São Carlos · SP',
  /**
   * Foto de capa. A ilustrativa é baixada pelo seed do backend (uploads/site/capa-lanches.webp; troque só a capa com: python -m scripts.update_hero).
   * Para usar uma foto real, substitua esse arquivo ou aponte para outro caminho.
   * Use null para a capa só com o fundo escuro e o efeito de brasa.
   */
  heroImage: '/uploads/site/capa-lanches.webp' as string | null,

  // ----- Rodapé -----
  /** Ex.: 'Rua Exemplo, 123 · Centro' */
  address: 'Rua Orlando Damiano, 1.981 · Jardim Macarengo',
  /** Link do Google Maps do restaurante (opcional). */
  mapsUrl:
    'https://www.google.com/maps/search/?api=1&query=Rua%20Orlando%20Damiano%201.981%2C%20Jardim%20Macarengo%2C%20S%C3%A3o%20Carlos%20-%20SP',
  /** Ex.: ['Terça a sexta · 11h às 15h e 18h às 23h', 'Sábado e domingo · 11h às 23h'] */
  hours: [] as string[],
  /** Ex.: '(16) 3333-3333' */
  phone: '(16) 99709-2704',
  /** Só os números, com DDI e DDD. Ex.: '5516999999999' */
  whatsapp: '5516988621841',
  /** Usuário do Instagram, sem o @. Ex.: 'injoy'. Vazio esconde o destaque do Instagram. */
  instagram: '',
}
