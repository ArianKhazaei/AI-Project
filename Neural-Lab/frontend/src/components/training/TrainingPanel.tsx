import { useEffect, useRef, useState } from 'react'
import {
  CartesianGrid,
  Legend,
  Line,
  LineChart,
  ResponsiveContainer,
  Tooltip,
  XAxis,
  YAxis,
} from 'recharts'
import type { NetworkConfig, TrainingConfig } from '../../types/network'
import type { PreparedDatasetInfo } from '../../types/dataset'
import './TrainingPanel.css'

interface Props {
  config: NetworkConfig
  onConfigChange: (config: NetworkConfig) => void
  preparedDataset: PreparedDatasetInfo | null
  modelName: string
  onModelNameChange: (name: string) => void
  onSavePackage: (jobId: string | null, status: string) => Promise<void>
}

interface EpochMetric {
  epoch: number
  train_loss: number
  validation_loss?: number
  train_accuracy?: number
  validation_accuracy?: number
}

interface TrainingResult {
  device: string
  loss: string
  epochs_completed: number
  samples_trained: number
  validation_samples: number
}
interface TrainingSnapshot {
  id: string
  status: string
  history: EpochMetric[]
  progress: {
    epoch: number
    batch: number
    total_batches: number
    samples_seen: number
    total_samples: number
  } | null
  control: {
    paused: boolean
    step_permits: number
  }
  events: Array<Record<string, unknown>>
}

const DEFAULT_TRAINING: TrainingConfig = {
  epochs: 50,
  batch_size: 32,
  learning_rate: 0.001,
  optimizer: 'adam',
  loss: 'auto',
  weight_decay: 0,
  momentum: 0.9,
  gradient_clip: null,
  seed: 42,
}

const API = 'http://127.0.0.1:8000/api/training'
const MODELS_API = 'http://127.0.0.1:8000/api/models'

export default function TrainingPanel({
  config,
  onConfigChange,
  preparedDataset,
  modelName,
}: Props) {
  const [jobId, setJobId] = useState<string | null>(null)
  const [status, setStatus] = useState('idle')
  const [history, setHistory] = useState<EpochMetric[]>([])
  const [progress, setProgress] = useState<TrainingSnapshot['progress']>(null)
  const [paused, setPaused] = useState(false)
  const [error, setError] = useState('')
  const [starting, setStarting] = useState(false)
  const [result, setResult] = useState<TrainingResult | null>(null)
  const [importing, setImporting] = useState(false)
  const [importedModel, setImportedModel] = useState<string | null>(null)
  const [savingWeights, setSavingWeights] = useState(false)

  const importInput = useRef<HTMLInputElement>(null)

  const training = config.training ?? DEFAULT_TRAINING
  const isActive = status === 'queued' || status === 'running'
  const completedEpochs = history.length

  const updateTraining = (patch: Partial<TrainingConfig>) => {
    onConfigChange({
      ...config,
      training: { ...training, ...patch },
    })
  }

  useEffect(() => {
    if (!jobId) return

    const socket = new WebSocket(
      `ws://127.0.0.1:8000/api/training/${jobId}/ws`,
    )

    const loadFinalResult = async () => {
      try {
        const response = await fetch(`${API}/${jobId}`)
        if (!response.ok) return
        const data = await response.json()
        setResult(data.result ?? null)
        if (data.error) setError(data.error)
      } catch {
        setError('دریافت نتیجه نهایی آموزش ناموفق بود.')
      }
    }
    socket.onmessage = event => {
      let message: Record<string, unknown>
      try {
        message = JSON.parse(event.data)
      } catch {
        return
      }

      if (message.type === 'snapshot') {
        const snapshot = message as unknown as TrainingSnapshot
        setStatus(snapshot.status)
        setHistory(snapshot.history ?? [])
        setProgress(snapshot.progress ?? null)
        setPaused(snapshot.control?.paused ?? false)
        return
      }

      if (message.type === 'batch') {
        setProgress(message as unknown as TrainingSnapshot['progress'])
        return
      }

      if (message.type === 'epoch') {
        const metric = message as unknown as EpochMetric
        setHistory(current => {
          const index = current.findIndex(item => item.epoch === metric.epoch)
          if (index === -1) return [...current, metric]
          const next = [...current]
          next[index] = metric
          return next
        })
        return
      }

      if (message.type === 'control') {
        setPaused(Boolean(message.paused))
        return
      }

      if (message.type === 'status') {
        setStatus(String(message.status ?? 'running'))
        if (message.error) setError(String(message.error))
        if (message.status === 'completed' || message.status === 'failed') void loadFinalResult()
      }
    }

    socket.onerror = () => {
      setError('ارتباط زنده با سرور آموزش برقرار نشد.')
    }

    return () => socket.close()
  }, [jobId])

  const startTraining = async () => {
    if (!preparedDataset) return

    setStarting(true)
    setError('')
    setHistory([])
    setProgress(null)
    setPaused(false)

    try {
      const response = await fetch(`${API}/start`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          prepared_id: preparedDataset.prepared_id,
          network: {
            ...config,
            training,
          },
        }),
      })

      const data = await response.json()
      if (!response.ok) {
        throw new Error(data.detail || 'شروع آموزش ناموفق بود.')
      }

      setStatus(data.status)
      setJobId(data.job_id)
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'خطا در شروع آموزش.')
      setStatus('failed')
    } finally {
      setStarting(false)
    }
  }

  const sendControl = async (action: 'pause' | 'resume' | 'step') => {
    if (!jobId) return

    setError('')
    try {
      const response = await fetch(`${API}/${jobId}/${action}`, {
        method: 'POST',
      })
      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'عملیات کنترلی ناموفق بود.')
      }

      if (typeof data.paused === 'boolean') {
        setPaused(data.paused)
      }
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'خطا در کنترل آموزش.')
    }
  }

  const saveModelConfig = async () => {
    try {
      const payload = {
        format: 'neural-lab-config',
        version: 1,
        exported_at: new Date().toISOString(),
        config,
      }

      const blob = new Blob(
        [JSON.stringify(payload, null, 2)],
        { type: 'application/json' },
      )

      type SaveFilePicker = (
        options: {
          suggestedName: string
          types: {
            description: string
            accept: Record<string, string[]>
          }[]
        }
      ) => Promise<{
        createWritable: () => Promise<{
          write: (data: Blob) => Promise<void>
          close: () => Promise<void>
        }>
      }>

      const picker = (
        window as Window & { showSaveFilePicker?: SaveFilePicker }
      ).showSaveFilePicker

      if (!picker) {
        throw new Error('Save As is not supported. Use an updated Chrome browser.')
      }

      const handle = await picker({
        suggestedName: 'neural-lab-model.json',
        types: [{
          description: 'Neural Lab Model Configuration',
          accept: { 'application/json': ['.json'] },
        }],
      })

      const writable = await handle.createWritable()
      await writable.write(blob)
      await writable.close()
      setError('')
    } catch (cause) {
      if (cause instanceof DOMException && cause.name === 'AbortError') return
      setError(cause instanceof Error ? cause.message : 'Model configuration save failed.')
    }
  }

  const importModel = async (file?: File) => {
    if (!file) return

    const extension = file.name.toLowerCase().split('.').pop()
    if (extension !== 'pt' && extension !== 'json') {
      setError('Only .pt and .json model files are accepted.')
      return
    }

    setImporting(true)
    setError('')

    try {
      if (extension === 'json') {
        const payload = JSON.parse(await file.text())

        if (
          payload?.format !== 'neural-lab-config' ||
          payload?.version !== 1 ||
          !payload.config ||
          !['MLP', 'CNN', 'RNN'].includes(payload.config.architecture) ||
          !['classification', 'regression', 'unsupervised'].includes(payload.config.task) ||
          !Array.isArray(payload.config.layers) ||
          !Array.isArray(payload.config.preprocessing?.steps)
        ) {
          throw new Error('Invalid Neural Lab configuration file.')
        }

        onConfigChange(payload.config as NetworkConfig)
        setImportedModel(null)
        setResult(null)
        setJobId(null)
        setHistory([])
        setProgress(null)
        setStatus('idle')
        setPaused(false)
      } else {
        const formData = new FormData()
        formData.append('file', file)

        const response = await fetch(`${MODELS_API}/import`, {
          method: 'POST',
          body: formData,
        })
        const data = await response.json()

        if (!response.ok) {
          throw new Error(data.detail || 'Model import failed.')
        }

        if (!data.config || !data.model_id) {
          throw new Error('Imported model response is incomplete.')
        }

        onConfigChange(data.config as NetworkConfig)
        setImportedModel(data.model_id)
        setResult(null)
        setJobId(null)
        setHistory([])
        setProgress(null)
        setStatus('idle')
        setPaused(false)
      }
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'Model import failed.')
    } finally {
      setImporting(false)
      if (importInput.current) importInput.current.value = ''
    }
  }

  const saveWeights = async () => {
    if (!jobId || status !== 'completed') {
      setError('ابتدا آموزش مدل باید با موفقیت کامل شود.')
      return
    }

    setSavingWeights(true)
    setError('')

    const sendSave = async (overwrite: boolean) => fetch(
      `${MODELS_API}/packages/${encodeURIComponent(modelName)}/weights/save`,
      {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ config, job_id: jobId, overwrite }),
      },
    )

    try {
      let response = await sendSave(false)
      let data = await response.json()

      if (response.status === 409 && window.confirm('وزن‌هایی از قبل در این پکیج وجود دارد. بازنویسی شوند؟')) {
        response = await sendSave(true)
        data = await response.json()
      }

      if (!response.ok) {
        throw new Error(data.detail || 'ذخیره وزن‌های مدل ناموفق بود.')
      }

      setError('')
      window.alert(`وزن‌های مدل در پکیج ${modelName} ذخیره شدند.`)
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : 'ذخیره وزن‌های مدل ناموفق بود.')
    } finally {
      setSavingWeights(false)
    }
  }

  const progressPercent = progress && progress.total_batches > 0
    ? Math.min(100, (progress.batch / progress.total_batches) * 100)
    : 0

  return (
    <section className="training-panel" dir="rtl">
      <div className="training-heading">
        <div>
          <span className="eyebrow">بهینه‌سازی مدل</span>
          <h2>آموزش شبکه عصبی</h2>
          <p>تنظیم پارامترها، اجرای آموزش و مشاهده روند یادگیری</p>
        </div>
        <span className={`training-status status-${status}`}>
          {({
            idle: 'آماده',
            queued: 'در صف',
            running: paused ? 'متوقف‌شده' : 'در حال آموزش',
            completed: 'تکمیل‌شده',
            failed: 'ناموفق',
          } as Record<string, string>)[status] ?? status}
        </span>
      </div>

      {!preparedDataset && (
        <div className="training-notice">
          ابتدا دیتاست را بارگذاری و با موفقیت آماده‌سازی کنید.
        </div>
      )}

      {preparedDataset && (
        <div className="training-dataset-info">
          <span>Dataset: <strong>{preparedDataset.name}</strong></span>
          <span>Samples: <strong>{preparedDataset.samples.toLocaleString('en-US')}</strong></span>
          <span>Device: <strong>{preparedDataset.device.toUpperCase()}</strong></span>
          <span>Task: <strong>{preparedDataset.task.toUpperCase()}</strong></span>
        </div>
      )}

      <div className="training-config">
        <label>
          تعداد Epoch
          <input type="number" min="1" max="10000" value={training.epochs}
            disabled={isActive}
            onChange={event => updateTraining({ epochs: Math.max(1, Number(event.target.value)) })} />
        </label>
        <label>
          Batch Size
          <input type="number" min="1" max="65536" value={training.batch_size}
            disabled={isActive}
            onChange={event => updateTraining({ batch_size: Math.max(1, Number(event.target.value)) })} />
        </label>
        <label>
          Learning Rate
          <input type="number" min="0.000001" max="1" step="any"
            value={training.learning_rate} disabled={isActive}
            onChange={event => updateTraining({ learning_rate: Math.max(0.000001, Number(event.target.value)) })} />
        </label>
        <label>
          Optimizer
          <select value={training.optimizer} disabled={isActive}
            onChange={event => updateTraining({ optimizer: event.target.value as TrainingConfig['optimizer'] })}>
            <option value="adam">Adam</option>
            <option value="adamw">AdamW</option>
            <option value="sgd">SGD</option>
            <option value="rmsprop">RMSprop</option>
          </select>
        </label>
        <label>
          Loss Function
          <select value={training.loss} disabled={isActive}
            onChange={event => updateTraining({ loss: event.target.value as TrainingConfig['loss'] })}>
            <option value="auto">خودکار</option>
            {config.task === 'classification' ? (
              <option value="cross_entropy">آنتروپی متقاطع</option>
            ) : (
              <>
                <option value="mse">MSE</option>
                <option value="mae">MAE</option>
                <option value="huber">Huber</option>
              </>
            )}
          </select>
        </label>
        <label>
          Weight Decay
          <input type="number" min="0" step="any" value={training.weight_decay}
            disabled={isActive}
            onChange={event => updateTraining({ weight_decay: Math.max(0, Number(event.target.value)) })} />
        </label>
      </div>

      <div className="training-actions">
        <button className="training-start" type="button" onClick={startTraining}
          disabled={!preparedDataset || isActive || starting}>
          {starting ? 'در حال ارسال...' : 'شروع آموزش'}
        </button>
        <button type="button" onClick={() => sendControl('pause')} disabled={!isActive || paused}>توقف موقت</button>
        <button type="button" onClick={() => sendControl('resume')} disabled={!isActive || !paused}>ادامه</button>
        <button type="button" onClick={() => sendControl('step')} disabled={!isActive || !paused}>گام بعدی</button>
        <button type="button" onClick={saveModelConfig}>ذخیره JSON</button>
        <button type="button" onClick={saveWeights}
          disabled={status !== 'completed' || !jobId || savingWeights}>
          {savingWeights ? 'در حال ذخیره...' : 'ذخیره وزن‌ها'}
        </button>
        <button type="button" onClick={() => importInput.current?.click()}
          disabled={importing || isActive}>
          {importing ? 'Importing...' : 'Import Model'}
        </button>
        <input ref={importInput} type="file" accept=".pt,.json" hidden
          onChange={event => importModel(event.target.files?.[0])} />
      </div>

      {importedModel && (
        <div className="training-notice">
          Model imported successfully. Network configuration loaded into the editor.
          <span> ID: {importedModel}</span>
        </div>
      )}

      {error && <div className="training-error">{error}</div>}

      {isActive && (
        <div className="training-progress">
          <div className="training-progress-label">
            <span>Epoch {progress?.epoch ?? completedEpochs} / {training.epochs}</span>
            <span>Batch {progress?.batch ?? 0} / {progress?.total_batches ?? 0}</span>
          </div>
          <div className="training-progress-track">
            <div style={{ width: `${progressPercent}%` }} />
          </div>
          <small>
            {progress
              ? `${progress.samples_seen.toLocaleString('en-US')} / ${progress.total_samples.toLocaleString('en-US')} samples`
              : 'در انتظار شروع پردازش...'}
          </small>
        </div>
      )}

      {result && (
        <div className="training-final-result">
          <h3>نتیجه نهایی آموزش</h3>
          <div className="training-metrics">
            <div className="training-metric"><span>دستگاه پردازش</span><strong>{result.device.toUpperCase()}</strong></div>
            <div className="training-metric"><span>تابع خطا</span><strong>{result.loss}</strong></div>
            <div className="training-metric"><span>دوره‌های تکمیل‌شده</span><strong>{result.epochs_completed}</strong></div>
            <div className="training-metric"><span>نمونه‌های آموزش‌دیده</span><strong>{result.samples_trained.toLocaleString('en-US')}</strong></div>
            <div className="training-metric"><span>نمونه‌های اعتبارسنجی</span><strong>{result.validation_samples.toLocaleString('en-US')}</strong></div>
          </div>
        </div>
      )}

      {history.length > 0 && (
        <div className="training-metrics">
          <div className="training-metric">
            <span>آخرین Train Loss</span>
            <strong>{history[history.length - 1].train_loss.toFixed(5)}</strong>
          </div>
          {history[history.length - 1].validation_loss !== undefined && (
            <div className="training-metric">
              <span>آخرین Validation Loss</span>
              <strong>{history[history.length - 1].validation_loss!.toFixed(5)}</strong>
            </div>
          )}
          {history[history.length - 1].train_accuracy !== undefined && (
            <div className="training-metric">
              <span>دقت آموزش</span>
              <strong>{(history[history.length - 1].train_accuracy! * 100).toFixed(2)}%</strong>
            </div>
          )}
          {history[history.length - 1].validation_accuracy !== undefined && (
            <div className="training-metric">
              <span>دقت اعتبارسنجی</span>
              <strong>{(history[history.length - 1].validation_accuracy! * 100).toFixed(2)}%</strong>
            </div>
          )}
        </div>
      )}

      {history.length > 0 && (
        <div className="training-chart">
          <h3>خطای آموزش</h3>
          <ResponsiveContainer width="100%" height={280}>
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="#29384d" />
              <XAxis dataKey="epoch" stroke="#91a2b8" />
              <YAxis stroke="#91a2b8" />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="train_loss" name="Train Loss"
                stroke="#55d6c2" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="validation_loss" name="Validation Loss"
                stroke="#a78bfa" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}

      {history.some(item => item.train_accuracy !== undefined) && (
        <div className="training-chart">
          <h3>دقت آموزش</h3>
          <ResponsiveContainer width="100%" height={260}>
            <LineChart data={history}>
              <CartesianGrid strokeDasharray="3 3" stroke="#29384d" />
              <XAxis dataKey="epoch" stroke="#91a2b8" />
              <YAxis domain={[0, 1]} stroke="#91a2b8" />
              <Tooltip />
              <Legend />
              <Line type="monotone" dataKey="train_accuracy" name="Train Accuracy"
                stroke="#55d6c2" strokeWidth={2} dot={false} />
              <Line type="monotone" dataKey="validation_accuracy" name="Validation Accuracy"
                stroke="#a78bfa" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      )}
    </section>
  )
}






