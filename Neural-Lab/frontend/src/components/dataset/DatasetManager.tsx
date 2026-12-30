import './DatasetManager.css'
import { useEffect, useRef, useState } from 'react'
import type { ChangeEvent } from 'react'
import { parseCSV } from '../../utils/datasetParser'
import type {
  Dataset,
  TensorDataset,
  DatasetBinding,
  PreparedDatasetInfo,
} from '../../types/dataset'
import type { NetworkConfig, NetworkLayer } from '../../types/network'
import DatasetPreview from './DatasetPreview'

interface Props {
  config: NetworkConfig
  onConfigChange: (config: NetworkConfig) => void
  onBindingChange: (binding: DatasetBinding | null) => void
  onPreparedChange: (prepared: PreparedDatasetInfo | null) => void
  onSourceFileChange: (file: File | null, selection: Record<string, unknown>) => void
  pendingDataset: { file: File; selection: Record<string, unknown> } | null
  onPendingDatasetHandled: () => void
}

function createDemoDataset(): Dataset {
  return {
    name: 'داده نمونه آموزشی',
    headers: ['Hours', 'Attendance', 'Score', 'Result'],
    rows: [
      ['2', '60', '45', 'Fail'],
      ['3', '65', '52', 'Fail'],
      ['4', '70', '58', 'Pass'],
      ['5', '75', '65', 'Pass'],
      ['6', '80', '72', 'Pass'],
      ['7', '85', '78', 'Pass'],
      ['1', '50', '30', 'Fail'],
      ['8', '90', '88', 'Pass'],
      ['4', '55', '49', 'Fail'],
      ['9', '95', '94', 'Pass'],
      ['3', '70', '56', 'Pass'],
      ['6', '65', '69', 'Pass'],
    ],
  }
}

function datasetToCSV(dataset: Dataset) {
  const escape = (value: string) =>
    `"${value.replace(/"/g, '""')}"`
  return [
    dataset.headers.map(escape).join(','),
    ...dataset.rows.map(row => row.map(escape).join(',')),
  ].join('\n')
}

export default function DatasetManager({ config, onConfigChange, onBindingChange, onPreparedChange, onSourceFileChange, pendingDataset, onPendingDatasetHandled }: Props) {
  const fileInput = useRef<HTMLInputElement>(null)
  const [dataset, setDataset] = useState<Dataset | null>(null)
  const [tensorDataset, setTensorDataset] = useState<TensorDataset | null>(null)
  const [sourceFile, setSourceFile] = useState<File | null>(null)
  const [features, setFeatures] = useState<string[]>([])
  const [target, setTarget] = useState('')
  const [inputArray, setInputArray] = useState('')
  const [targetArray, setTargetArray] = useState('')
  const [error, setError] = useState('')
  const [loading, setLoading] = useState(false)
  const [prepared, setPrepared] = useState<PreparedDatasetInfo | null>(null)
  const [dimensionDrafts, setDimensionDrafts] = useState<Record<number, string>>({})

  useEffect(() => {
    onPreparedChange(prepared)
  }, [prepared, onPreparedChange])

  useEffect(() => {
    if (dataset) {
      onBindingChange({
        name: dataset.name,
        format: 'CSV',
        input: features,
        target: config.task === 'unsupervised' ? '' : target,
      })
    } else if (tensorDataset) {
      onBindingChange({
        name: tensorDataset.name,
        format: tensorDataset.format.toUpperCase(),
        input: inputArray ? [inputArray] : [],
        target: config.task === 'unsupervised' ? '' : targetArray,
      })
    } else {
      onBindingChange(null)
    }
  }, [
    dataset, tensorDataset, features, target,
    inputArray, targetArray, config.task, onBindingChange,
  ])

  useEffect(() => {
    const selection = dataset
      ? { features, target }
      : tensorDataset
        ? { input_array: inputArray, target_array: targetArray }
        : {}
    onSourceFileChange(sourceFile, selection)
  }, [sourceFile, dataset, tensorDataset, features, target, inputArray, targetArray, onSourceFileChange])

  const applyDataset = (next: Dataset, file: File, savedSelection?: Record<string, unknown>) => {
    setDataset(next)
    setTensorDataset(null)
    setSourceFile(file)
    const savedFeatures = Array.isArray(savedSelection?.features)
      ? savedSelection.features.filter((value): value is string => typeof value === 'string' && next.headers.includes(value))
      : []
    const savedTarget = typeof savedSelection?.target === 'string' && next.headers.includes(savedSelection.target)
      ? savedSelection.target
      : ''
    setFeatures(savedFeatures.length ? savedFeatures : next.headers.slice(0, -1))
    setTarget(savedTarget || next.headers[next.headers.length - 1] || '')
    setInputArray('')
    setTargetArray('')
    setPrepared(null)
    setError('')
  }

  const applyTensorDataset = (next: TensorDataset, file: File, savedSelection?: Record<string, unknown>) => {
    setDataset(null)
    setTensorDataset(next)
    setSourceFile(file)
    setFeatures([])
    setTarget('')
    const names = next.arrays.map(array => array.name)
    const savedInput = typeof savedSelection?.input_array === 'string' && names.includes(savedSelection.input_array)
      ? savedSelection.input_array : ''
    const savedTarget = typeof savedSelection?.target_array === 'string' && names.includes(savedSelection.target_array)
      ? savedSelection.target_array : ''
    setInputArray(savedInput || next.arrays[0]?.name || '')
    setTargetArray(savedTarget || next.arrays.find(array => array.name !== (savedInput || next.arrays[0]?.name))?.name || '')
    setPrepared(null)
    setError('')
  }

  const processFile = async (file: File, savedSelection?: Record<string, unknown>) => {
    setLoading(true)
    setError('')

    try {
      const extension = file.name.split('.').pop()?.toLowerCase()

      if (extension === 'csv') {
        if (file.size > 20 * 1024 * 1024) {
          throw new Error('حداکثر حجم فایل CSV برابر ۲۰ مگابایت است.')
        }
        applyDataset(parseCSV(await file.text(), file.name), file, savedSelection)
      } else if (extension === 'npy' || extension === 'npz') {
        if (file.size > 100 * 1024 * 1024) {
          throw new Error('حداکثر حجم فایل برابر ۱۰۰ مگابایت است.')
        }

        const formData = new FormData()
        formData.append('file', file)

        const response = await fetch('http://127.0.0.1:8000/api/datasets/inspect', {
          method: 'POST',
          body: formData,
        })
        const result = await response.json()

        if (!response.ok) {
          throw new Error(result.detail || 'خطا در پردازش فایل.')
        }
        if (result.data_type !== 'tensor' || !Array.isArray(result.arrays) || !result.arrays.length) {
          throw new Error('ساختار آرایه‌های فایل معتبر نیست.')
        }

        applyTensorDataset(result as TensorDataset, file, savedSelection)
      } else {
        throw new Error('فرمت پشتیبانی‌شده: CSV، NPY و NPZ')
      }
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'خطا در خواندن فایل.')
    } finally {
      setLoading(false)
    }
  }

  const handleFile = async (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0]
    if (file) await processFile(file)
    event.target.value = ''
  }

  useEffect(() => {
    if (!pendingDataset) return
    void processFile(pendingDataset.file, pendingDataset.selection)
      .finally(onPendingDatasetHandled)
  }, [pendingDataset])

  const clearDataset = () => {
    setDataset(null)
    setTensorDataset(null)
    setSourceFile(null)
    setFeatures([])
    setTarget('')
    setInputArray('')
    setTargetArray('')
    setPrepared(null)
    setError('')
  }

  const prepare = async () => {
    if (!sourceFile) {
      setError('فایل داده در دسترس نیست.')
      return
    }
    if (dataset && features.length === 0) {
      setError('حداقل یک Feature انتخاب کنید.')
      return
    }
    if (config.task !== 'unsupervised' && dataset && !target) {
      setError('ستون Target را انتخاب کنید.')
      return
    }
    if (tensorDataset && !inputArray) {
      setError('آرایه ورودی را انتخاب کنید.')
      return
    }
    if (tensorDataset && config.task !== 'unsupervised' && !targetArray) {
      setError('آرایه هدف را انتخاب کنید.')
      return
    }

    setLoading(true)
    setError('')
    setPrepared(null)

    try {
      const formData = new FormData()
      formData.append('file', sourceFile)
      formData.append('network', JSON.stringify(config))
      formData.append('selection', JSON.stringify(
        dataset
          ? { features, target }
          : { input_array: inputArray, target_array: targetArray },
      ))

      const response = await fetch('http://127.0.0.1:8000/api/datasets/prepare', {
        method: 'POST',
        body: formData,
      })
      const result = await response.json()

      if (!response.ok) {
        throw new Error(result.detail || 'آماده‌سازی داده ناموفق بود.')
      }

      setPrepared(result as PreparedDatasetInfo)
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'خطا در آماده‌سازی داده.')
    } finally {
      setLoading(false)
    }
  }

  const preprocessingSteps = config.preprocessing?.steps ?? []

  const updateSteps = (steps: NetworkConfig['preprocessing']['steps']) => {
    onConfigChange({
      ...config,
      preprocessing: { steps },
    })
    setPrepared(null)
    setError('')
  }

  const addPreprocessingStep = (type: 'normalization' | 'flatten' | 'permute' | 'reshape') => {
    const next = [...preprocessingSteps]

    if (type === 'normalization') {
      if (next.some(step => 'type' in step && 'type' in step && step.type === 'normalization')) return
      next.push({
        type: 'normalization',
        method: 'min_max',
        feature_range: [0, 1],
      })
    } else if (type === 'flatten') {
      next.push({ operation: 'flatten' })
    } else if (type === 'permute') {
      next.push({ operation: 'permute', dimensions: [1, 2, 0] })
    } else {
      next.push({ operation: 'reshape', dimensions: [] })
    }

    updateSteps(next)
  }

  const updateStep = (
    index: number,
    step: NetworkConfig['preprocessing']['steps'][number],
  ) => {
    const next = [...preprocessingSteps]
    next[index] = step
    updateSteps(next)
  }

  const moveStep = (index: number, direction: -1 | 1) => {
    const targetIndex = index + direction
    if (targetIndex < 0 || targetIndex >= preprocessingSteps.length) return

    const next = [...preprocessingSteps]
    ;[next[index], next[targetIndex]] = [next[targetIndex], next[index]]
    updateSteps(next)
  }

  const removeStep = (index: number) => {
    updateSteps(preprocessingSteps.filter((_, i) => i !== index))
  }

  const loadDemo = () => {
    const demo = createDemoDataset()
    const file = new File([datasetToCSV(demo)], 'demo-dataset.csv', {
      type: 'text/csv',
    })
    applyDataset(demo, file)
  }

  return (
    <section className="dataset-manager" dir="rtl">
      <div className="dataset-heading">
        <div>
          <span className="eyebrow">مدیریت داده</span>
          <h2>مدیریت داده‌ها</h2>
          <p>داده‌های آموزشی شبکه عصبی را انتخاب و بررسی کنید.</p>
        </div>
        <span className="dataset-status">
          {dataset || tensorDataset ? 'DATA LOADED' : 'NO DATA'}
        </span>
      </div>

      <div className="dataset-actions">
        <button type="button" className="dataset-primary-button"
          onClick={() => fileInput.current?.click()} disabled={loading}>
          {loading ? 'در حال پردازش...' : 'بارگذاری فایل داده'}
        </button>
        <button type="button" className="dataset-secondary-button"
          onClick={loadDemo} disabled={loading}>
          بارگذاری داده نمونه
        </button>
        <button type="button" className="dataset-secondary-button"
          onClick={clearDataset} disabled={!dataset && !tensorDataset}>
          پاک‌سازی
        </button>
        <input ref={fileInput} type="file" accept=".csv,.npy,.npz"
          hidden onChange={handleFile} />
      </div>

      <div className="dataset-content">
      {error && <div className="dataset-error">{error}</div>}

      {!dataset && !tensorDataset ? (
        <div className="dataset-empty-state">
          <span className="dataset-upload-icon">داده</span>
          <strong>هنوز دیتاستی بارگذاری نشده است</strong>
          <p>یک فایل CSV، NPY یا NPZ انتخاب کنید.</p>
          <small>CSV: حداکثر ۲۰ مگابایت | NPY/NPZ: حداکثر ۱۰۰ مگابایت</small>
        </div>
      ) : dataset ? (
        <>
          <div className="dataset-file-info">
            <span>دیتاست فعال</span>
            <strong>{dataset.name}</strong>
            <span>CSV / داده جدولی</span>
          </div>
          <DatasetPreview dataset={dataset} features={features} target={target}
            onFeaturesChange={value => { setFeatures(value); setPrepared(null) }}
            onTargetChange={value => { setTarget(value); setPrepared(null) }} />
          <div className="dataset-validation">
            {features.length === 0 ? 'حداقل یک Feature انتخاب کنید.'
              : config.task !== 'unsupervised' && !target ? 'یک ستون Target انتخاب کنید.'
              : 'انتخاب ستون‌ها انجام شده است.'}
          </div>
        </>
      ) : tensorDataset ? (
        <>
          <div className="dataset-file-info">
            <span>دیتاست فعال</span>
            <strong>{tensorDataset.name}</strong>
            <span>{tensorDataset.format.toUpperCase()} / Tensor</span>
          </div>

          <section className="tensor-arrays-panel"><div className="dataset-section-heading">
            <h3>آرایه‌های موجود</h3><span>اطلاعات آرایه</span>
          </div>
          <div className="tensor-array-list">
            {tensorDataset.arrays.map(array => (
              <div className="tensor-array-card" key={array.name}>
                <strong>{array.name}</strong>
                <span>Shape: [{array.shape.join(', ')}]</span>
                <span>Type: {array.dtype}</span>
                <span>Dimensions: {array.ndim}</span>
                <span>Elements: {array.size.toLocaleString('en-US')}</span>
                
              </div>
            ))}
          </div>
          </section>

          <section className="tensor-selection-panel"><div className="dataset-section-heading">
            <h3>انتخاب آرایه‌های شبکه</h3><span>ورودی / هدف</span>
          </div>
          <div className="tensor-selection">
            <div className="tensor-select-field">
              <label htmlFor="tensor-input">آرایه ورودی (Input Array)</label>
              <select id="tensor-input" value={inputArray}
                onChange={event => {
                  const value = event.target.value
                  setInputArray(value)
                  if (value === targetArray) setTargetArray('')
                  setPrepared(null)
                }}>
                <option value="">انتخاب آرایه ورودی</option>
                {tensorDataset.arrays.map(array =>
                  <option key={array.name} value={array.name}>{array.name}</option>)}
              </select>
            </div>
            <div className="tensor-select-field">
              <label htmlFor="tensor-target">آرایه هدف (Target Array)</label>
              <select id="tensor-target" value={targetArray}
                disabled={config.task === 'unsupervised' || tensorDataset.arrays.length < 2}
                onChange={event => { setTargetArray(event.target.value); setPrepared(null) }}>
                <option value="">انتخاب آرایه هدف</option>
                {tensorDataset.arrays.filter(array => array.name !== inputArray).map(array =>
                  <option key={array.name} value={array.name}>{array.name}</option>)}
              </select>
            </div>
          </div>
          <div className="dataset-selection-summary">
            <span>آرایه ورودی: <strong>{inputArray || 'انتخاب نشده'}</strong></span>
            <span>آرایه هدف: <strong>{config.task === 'unsupervised' ? 'بدون هدف' : targetArray || 'انتخاب نشده'}</strong></span>
          </div>
          </section>
        </>
      ) : null}

      {(dataset || tensorDataset) && (
        <section className="preprocessing-panel">
          <div className="dataset-section-heading">
            <h3>پیش‌پردازش داده‌ها</h3>
            <span>مراحل پیش‌پردازش داده</span>
          </div>

          <p className="preprocessing-description">
            در این بخش می‌توانید مراحل پیش‌پردازش را به ترتیب دلخواه تعریف و تنظیم کنید.
          </p>

          <div className="preprocessing-add-actions">
            <button type="button"
              disabled={preprocessingSteps.some(step => 'type' in step && 'type' in step && step.type === 'normalization')}
              onClick={() => addPreprocessingStep('normalization')}>
              + Normalization
            </button>
            <button type="button" onClick={() => addPreprocessingStep('flatten')}>
              + Flatten
            </button>
            <button type="button" onClick={() => addPreprocessingStep('permute')}>
              + Permute
            </button>
            <button type="button" onClick={() => addPreprocessingStep('reshape')}>
              + Reshape
            </button>
          </div>

          {preprocessingSteps.length === 0 ? (
            <div className="preprocessing-empty">
              هنوز مرحله‌ای برای پیش‌پردازش اضافه نشده است.
            </div>
          ) : (
            <div className="preprocessing-list">
              {preprocessingSteps.map((step, index) => (
                <div className="preprocessing-item" key={index}>
                  <div className="preprocessing-item-heading">
                    <strong>
                      {index + 1}. {
                        'type' in step && 'type' in step
                          ? 'Normalization'
                          : step.operation.toUpperCase()
                      }
                    </strong>
                    <div className="preprocessing-item-actions">
                      <button type="button" title="انتقال به بالا"
                        disabled={index === 0}
                        onClick={() => moveStep(index, -1)}>↑</button>
                      <button type="button" title="انتقال به پایین"
                        disabled={index === preprocessingSteps.length - 1}
                        onClick={() => moveStep(index, 1)}>↓</button>
                      <button type="button" title="حذف"
                        onClick={() => removeStep(index)}>×</button>
                    </div>
                  </div>

                  {'type' in step && step.type === 'normalization' ? (
                    <div className="preprocessing-fields">
                      <label>
                        روش نرمال‌سازی
                        <select value={step.method}
                          onChange={event => updateStep(index, {
                            ...step,
                            method: event.target.value as typeof step.method,
                          })}>
                          <option value="none">بدون نرمال‌سازی</option>
                          <option value="min_max">مقیاس‌بندی Min-Max</option>
                          <option value="standardization">Standardization (Z-Score)</option>
                        </select>
                      </label>

                      {step.method === 'min_max' && (
                        <label>
                          Feature Range (Min, Max)
                          <div className="preprocessing-range">
                            <input type="number" step="any"
                              value={step.feature_range?.[0] ?? 0}
                              onChange={event => updateStep(index, {
                                ...step,
                                feature_range: [
                                  Number(event.target.value),
                                  step.feature_range?.[1] ?? 1,
                                ],
                              })} />
                            <input type="number" step="any"
                              value={step.feature_range?.[1] ?? 1}
                              onChange={event => updateStep(index, {
                                ...step,
                                feature_range: [
                                  step.feature_range?.[0] ?? 0,
                                  Number(event.target.value),
                                ],
                              })} />
                          </div>
                        </label>
                      )}
                    </div>
                  ) : 'operation' in step && step.operation === 'flatten' ? (
                    <p className="preprocessing-hint">
                      تمام ابعاد هر نمونه را به یک بردار تبدیل می‌کند و بُعد Batch را حفظ می‌کند.
                    </p>
                  ) : 'operation' in step && (step.operation === 'permute' || step.operation === 'reshape') ? (
                    <label className="preprocessing-field">
                      ابعاد (بدون Batch)
                      <input type="text" dir="ltr"
                        value={dimensionDrafts[index] ?? (step.dimensions ?? []).join(', ')}
                        placeholder={step.operation === 'reshape' ? '2, 2' : '1, 2, 0'}
                        onChange={event => {
                          const raw = event.target.value
                          setDimensionDrafts(current => ({ ...current, [index]: raw }))

                          const parts = raw.split(',').map(value => value.trim())
                          if (!raw.trim() || parts.some(value => value === '')) return

                          const values = parts.map(Number)
                          const valid = values.every(value =>
                            Number.isInteger(value) &&
                            (step.operation === 'reshape' ? value > 0 : value >= 0)
                          )

                          if (valid) updateStep(index, { ...step, dimensions: values })
                        }}
                        onBlur={() => setDimensionDrafts(current => {
                          const next = { ...current }
                          delete next[index]
                          return next
                        })} />
                    </label>
                  ) : null}
                </div>
              ))}
            </div>
          )}
          <div className="preprocessing-footer">
            تعداد مراحل: {preprocessingSteps.length}
          </div>
        </section>
      )}

      {(dataset || tensorDataset) && (
        <div className="dataset-prepare-area">
          <div className="dataset-section-heading">
            <h3>آماده‌سازی برای شبکه</h3><span>آماده‌سازی تنسور PyTorch</span>
          </div>
          <p className="dataset-prepare-note">
            معماری: {config.architecture} | مسئله: {config.task.toUpperCase()} |
            ورودی شبکه: {config.layers.find((layer): layer is NetworkLayer => layer.kind === 'layer' && layer.type === 'input')?.neurons} | خروجی شبکه: {config.layers.find((layer): layer is NetworkLayer => layer.kind === 'layer' && layer.type === 'output')?.neurons}
          </p>
          <button type="button" className="dataset-primary-button"
            onClick={prepare} disabled={loading}>
            {loading ? 'در حال آماده‌سازی...' : 'بررسی و آماده‌سازی Tensor'}
          </button>
        </div>
      )}

      {prepared && (
        <div className="dataset-prepared-result">
          <strong>داده با موفقیت آماده شد</strong>
          <div className="dataset-stats">
            <div className="dataset-stat"><span>نمونه‌ها</span><strong>{prepared.samples.toLocaleString('en-US')}</strong></div>
            <div className="dataset-stat"><span>ابعاد ورودی</span><strong>{`[${prepared.input_shape.join(', ')}]`}</strong></div>
            <div className="dataset-stat"><span>دستگاه پردازش</span><strong>{prepared.device.toUpperCase()}</strong></div>
          </div>
          <p>شناسه آماده‌سازی: <code>{prepared.prepared_id}</code></p>
          <p>نوع ورودی: {prepared.input_dtype} | نوع هدف: {prepared.target_dtype || 'ندارد'}</p>
          <p>Target Shape: {prepared.target_shape ? `[${prepared.target_shape.join(', ')}]` : 'بدون Target'}</p>
          {prepared.classes !== null && <p>تعداد کلاس‌ها: {prepared.classes}</p>}
        </div>
      )}
      </div>
    </section>
  )
}








