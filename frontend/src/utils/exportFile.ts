/**
 * Saves a Blob to disk.
 * - In Electron, triggers an anchor download so Electron's native Save As dialog
 *   and file-saved toast continue to handle the export.
 * - In supporting web browsers (Chromium/Edge/Brave), opens the native
 *   File System Access API Save As picker (`showSaveFilePicker`) so the user can
 *   choose where to save the file.
 * - In browsers without `showSaveFilePicker` (e.g. Firefox), falls back to a
 *   standard `<a download>` trigger.
 *
 * Returns `true` if a save was completed/initiated, or `false` if the user
 * cancelled the Save As picker.
 */
export async function exportBlobFile(blob: Blob, suggestedName: string): Promise<boolean> {
  const isElectron = typeof window !== 'undefined' && Boolean(window.electronAPI?.getPort)

  if (!isElectron && typeof window !== 'undefined' && 'showSaveFilePicker' in window) {
    try {
      const ext = suggestedName.includes('.') ? `.${suggestedName.split('.').pop()!.toLowerCase()}` : ''
      const mime =
        blob.type ||
        (ext === '.pdf'
          ? 'application/pdf'
          : ext === '.zip'
            ? 'application/zip'
            : ext === '.txt'
              ? 'text/plain'
              : 'application/octet-stream')
      const types = ext
        ? [{ description: `${ext.slice(1).toUpperCase()} File`, accept: { [mime]: [ext] } }]
        : undefined
      const handle = await (window as unknown as {
        showSaveFilePicker: (opts?: Record<string, unknown>) => Promise<{
          createWritable: () => Promise<{ write: (data: Blob) => Promise<void>; close: () => Promise<void> }>
        }>
      }).showSaveFilePicker({
        suggestedName,
        ...(types ? { types } : {}),
      })
      const writable = await handle.createWritable()
      await writable.write(blob)
      await writable.close()
      return true
    } catch (err: unknown) {
      if ((err as { name?: string })?.name === 'AbortError') {
        return false
      }
      // Fall through to anchor download if Save As picker fails
    }
  }

  const url = URL.createObjectURL(blob)
  const a = document.createElement('a')
  a.href = url
  a.download = suggestedName
  document.body.appendChild(a)
  a.click()
  document.body.removeChild(a)
  setTimeout(() => URL.revokeObjectURL(url), 1000)
  return true
}
