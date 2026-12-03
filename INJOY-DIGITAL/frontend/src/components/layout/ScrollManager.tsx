import { useEffect, useLayoutEffect, useRef } from 'react'
import { useLocation, useNavigationType } from 'react-router-dom'

/** Posição de rolagem de cada página visitada nesta aba (para o botão "voltar"). */
const positions = new Map<string, number>()

const jump = (top: number) => window.scrollTo({ top, left: 0, behavior: 'instant' as ScrollBehavior })

/**
 * Rolagem ao trocar de página:
 * - clicou num link (Produtos, Clube, Carrinho…): a página nova abre do começo;
 * - voltou (botão voltar do celular/navegador): retorna ao ponto onde estava;
 * - link com âncora (#secao): vai direto para a seção.
 * Também impede o navegador de reabrir o site no meio da página ao recarregar.
 */
export function ScrollManager() {
  const { pathname, search, hash } = useLocation()
  const navigationType = useNavigationType()
  const key = pathname + search
  const keyRef = useRef(key)

  useEffect(() => {
    try {
      window.history.scrollRestoration = 'manual'
    } catch {
      /* navegador antigo: segue o padrão dele */
    }
    const save = () => positions.set(keyRef.current, window.scrollY)
    window.addEventListener('scroll', save, { passive: true })
    return () => window.removeEventListener('scroll', save)
  }, [])

  useLayoutEffect(() => {
    keyRef.current = key
    let frame = 0

    if (navigationType === 'POP' && positions.has(key)) {
      // A página pode ainda estar carregando (cardápio, fotos): tenta por até 1,5 s.
      const target = positions.get(key) ?? 0
      const started = performance.now()
      const restore = () => {
        jump(target)
        const reached = Math.abs(window.scrollY - target) < 2
        if (!reached && performance.now() - started < 1500) frame = requestAnimationFrame(restore)
      }
      restore()
    } else if (hash) {
      const element = document.getElementById(decodeURIComponent(hash.slice(1)))
      if (element) element.scrollIntoView()
      else jump(0)
    } else {
      jump(0)
      // Um painel que estava aberto pode soltar a trava de rolagem logo depois: garante o topo.
      frame = requestAnimationFrame(() => jump(0))
    }
    return () => cancelAnimationFrame(frame)
    // Só ao mudar de endereço (não a cada renderização).
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [key])

  return null
}
