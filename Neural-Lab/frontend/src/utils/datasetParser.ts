import type { Dataset } from '../types/dataset'

export function parseCSV(text: string, name: string): Dataset {
  const input = text.replace(/^\uFEFF/, '')
  const firstLine = input.split(/\r?\n/)[0] ?? ''
  const delimiters = [',', ';', '\t']
  const delimiter = delimiters.reduce((best, current) =>
    firstLine.split(current).length > firstLine.split(best).length
      ? current
      : best
  , ',')

  const records: string[][] = []
  let row: string[] = []
  let cell = ''
  let quoted = false

  for (let i = 0; i < input.length; i++) {
    const char = input[i]

    if (char === '"') {
      if (quoted && input[i + 1] === '"') {
        cell += '"'
        i++
      } else {
        quoted = !quoted
      }
    } else if (char === delimiter && !quoted) {
      row.push(cell.trim())
      cell = ''
    } else if ((char === '\n' || char === '\r') && !quoted) {
      if (char === '\r' && input[i + 1] === '\n') i++
      row.push(cell.trim())
      if (row.some(value => value !== '')) records.push(row)
      row = []
      cell = ''
    } else {
      cell += char
    }
  }

  if (quoted) throw new Error('ساختار نقل‌قول‌ها در فایل CSV نامعتبر است.')

  row.push(cell.trim())
  if (row.some(value => value !== '')) records.push(row)

  if (records.length < 2) {
    throw new Error('فایل باید شامل عنوان ستون‌ها و حداقل یک ردیف داده باشد.')
  }

  const headers = records[0].map((value, index) =>
    value || `Column ${index + 1}`
  )

  if (new Set(headers).size !== headers.length) {
    throw new Error('نام ستون‌ها باید یکتا باشند.')
  }

  const rows = records.slice(1)

  const invalidRow = rows.findIndex(record => record.length !== headers.length)
  if (invalidRow !== -1) {
    throw new Error(`تعداد ستون‌های ردیف ${invalidRow + 2} با عنوان‌ها مطابقت ندارد.`)
  }

  return { name, headers, rows }
}
