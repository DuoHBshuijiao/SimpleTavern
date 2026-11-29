import { onMounted, onUnmounted, shallowRef } from 'vue'

interface DesktopState {
  phase: string
  version: string
  message: string
  session: string
  folders?: { misplacedData?: string | null; dataNote?: string | null }
}

const headers = { 'X-SimpleTavern-Desktop': '1' }
export const desktopState = shallowRef<DesktopState>()
export const desktopUnavailable = shallowRef(false)

export function useDesktopStatePolling(enabled: boolean) {
  if (!enabled) return
  let timer: number | undefined
  let alive = true
  const controller = new AbortController()

  async function poll() {
    try {
      const response = await fetch('/api/desktop/state', {
        headers, cache: 'no-store', signal: controller.signal,
      })
      if (!response.ok) throw new Error()
      desktopState.value = await response.json()
      desktopUnavailable.value = false
    } catch {
      if (alive) desktopUnavailable.value = true
    } finally {
      if (alive) timer = window.setTimeout(poll, 1500)
    }
  }

  onMounted(poll)
  onUnmounted(() => {
    alive = false
    controller.abort()
    window.clearTimeout(timer)
  })
}

export async function desktopAction(path: string) {
  if (!desktopState.value) throw new Error()
  const response = await fetch('/api/desktop/' + path, {
    method: 'POST', headers: { ...headers, 'X-Desktop-Session': desktopState.value.session },
  })
  if (!response.ok) throw new Error()
}
