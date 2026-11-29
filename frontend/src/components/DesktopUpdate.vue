<script setup lang="ts">
import { computed, ref } from 'vue'
import { desktopAction, desktopState as state, desktopUnavailable } from '../composables/useDesktopState'

const error = ref('')
const busy = ref(false)
async function act(path: string) {
  if (busy.value || !state.value) return
  busy.value = true
  error.value = ''
  try {
    await desktopAction(path)
  } catch {
    error.value = '操作失败，请重试。'
  } finally {
    busy.value = false
  }
}
const action = computed(() => state.value?.phase === 'ready' ? ['restart', '立即重启更新']
  : state.value?.phase === 'waiting' ? ['cancel', '取消重启']
  : state.value?.phase === 'available' ? ['download', '退出时更新'] : ['check', '检查更新'])
const unavailable = computed(() => busy.value || !state.value || desktopUnavailable.value)
const updateBlocked = computed(() => state.value?.phase === 'ready' && Boolean(state.value.folders?.misplacedData))
const updateDisabled = computed(() => unavailable.value || updateBlocked.value
  || ['checking', 'downloading', 'applying'].includes(state.value?.phase ?? ''))
const status = computed(() => {
  if (error.value) return error.value
  if (desktopUnavailable.value) return '正在等待本地服务恢复…'
  if (updateBlocked.value) return '更新已暂停'
  return state.value?.message || '正在读取版本…'
})
</script>
<template>
  <div class="settings-group">
    <div class="settings-group-title">桌面版 {{ state?.version }}</div>
    <p class="settings-readout" role="status">{{ status }}</p>
    <div class="flex flex-wrap gap-2">
      <button type="button" class="btn btn-sm btn-secondary" :disabled="updateDisabled"
        @click="act('update/' + action[0])">{{ action[1] }}</button>
      <button type="button" class="btn btn-sm btn-secondary" :disabled="unavailable"
        @click="act('open-folder/data_folder')">打开数据目录</button>
      <button type="button" class="btn btn-sm btn-secondary" :disabled="unavailable"
        @click="act('open-folder/extensions_folder')">打开扩展目录</button>
    </div>
    <p v-if="state?.folders?.dataNote" class="settings-readout">{{ state.folders.dataNote }}</p>
  </div>
</template>
