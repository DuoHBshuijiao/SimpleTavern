<script setup lang="ts">
import { computed, ref, watch } from 'vue'
import { TriangleAlert } from 'lucide-vue-next'
import { desktopAction, desktopState, desktopUnavailable } from '../composables/useDesktopState'

const notice = computed(() => desktopState.value?.folders?.misplacedData)
const error = ref(false)
const opening = ref(false)
watch(notice, () => { error.value = false })

async function openFolder() {
  opening.value = true
  try {
    await desktopAction('open-folder/misplaced_folder')
    error.value = false
  } catch {
    error.value = true
  } finally {
    opening.value = false
  }
}
</script>

<template>
  <Teleport to="body">
    <div v-if="notice" class="desktop-data-notice">
      <p role="alert">
        <TriangleAlert :size="18" aria-hidden="true" />
        <span>{{ error ? '无法打开文件夹，请从服务管理器重试。' : notice }}</span>
      </p>
      <button type="button" class="btn btn-sm btn-secondary" :disabled="opening || desktopUnavailable" @click="openFolder">
        打开误放目录
      </button>
    </div>
  </Teleport>
</template>

<style scoped>
.desktop-data-notice {
  position: fixed;
  z-index: calc(var(--z-notification) - 1);
  inset-block-start: 3.75rem;
  inset-inline: 1rem;
  margin-inline: auto;
  width: max-content;
  max-width: calc(100% - 2rem);
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 0.5rem 0.75rem;
  padding: 0.5rem 0.75rem;
  border-radius: var(--radius-lg);
  color: var(--color-warning-text);
  background: var(--color-surface-elevated);
  box-shadow: var(--shadow-heavy);
}

.desktop-data-notice p {
  display: flex;
  align-items: center;
  gap: 0.5rem;
  font-size: 1rem;
  line-height: 1.5;
}

.desktop-data-notice svg {
  flex-shrink: 0;
}
</style>
