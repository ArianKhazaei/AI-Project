import type {
  NetworkElement,
  NetworkLayer,
  NetworkOperation,
  NetworkActivation,
  ActivationType,
} from '../../types/network'

interface Props {
  element: NetworkElement
  onChange: (element: NetworkElement) => void
  onRemove: () => void
}

const activationLabels: Record<ActivationType, string> = {
  relu: 'ReLU',
  sigmoid: 'Sigmoid',
  tanh: 'Tanh',
  softmax: 'Softmax',
  gelu: 'GELU',
  leaky_relu: 'Leaky ReLU',
  none: 'None',
}

function parseابعاد(value: string, operation: 'permute' | 'reshape'): number[] {
  if (!value.trim()) return []

  return value.split(',').map(token => {
    const trimmed = token.trim()

    if (!trimmed) return Number.NaN

    const parsed = Number(trimmed)

    if (!Number.isInteger(parsed)) return Number.NaN
    if (operation === 'permute' && parsed < 0) return Number.NaN
    if (operation === 'reshape' && parsed < -1) return Number.NaN

    return parsed
  })
}

export default function NetworkElementSettings({
  element,
  onChange,
  onRemove,
}: Props) {
  if (element.kind === 'layer') {
    const layer = element as NetworkLayer
    const names = {
      input: 'Input Layer',
      hidden: 'Dense Layer',
      output: 'Output Layer',
    }

    return (
      <div className="layer-settings">
        <div className="layer-settings-heading">
          <div>
            <span className="eyebrow">ویژگی‌های لایه</span>
            <strong>{names[layer.type]}</strong>
          </div>
          <span className="status-badge">لایه</span>
        </div>

        <div className="setting-group">
          <label htmlFor="element-neurons">تعداد نورون‌ها</label>
          <input
            id="element-neurons"
            className="number-input"
            type="number"
            min={1}
            max={4096}
            value={layer.neurons}
            onChange={event => {
              const value = Number(event.target.value)
              if (Number.isInteger(value) && value >= 1 && value <= 4096) {
                onChange({ ...layer, neurons: value })
              }
            }}
          />
        </div>

        {layer.type === 'hidden' ? (
          <button type="button" className="remove-layer-button" onClick={onRemove}>
            حذف این لایه
          </button>
        ) : (
          <p className="protected-layer-note">
            لایه‌های ورودی و خروجی ضروری هستند و قابل حذف نیستند.
          </p>
        )}
      </div>
    )
  }

  if (element.kind === 'activation') {
    const activation = element as NetworkActivation

    return (
      <div className="layer-settings">
        <div className="layer-settings-heading">
          <div>
            <span className="eyebrow">ویژگی‌های فعال‌ساز</span>
            <strong>تابع فعال‌ساز</strong>
          </div>
          <span className="status-badge">فعال‌ساز</span>
        </div>

        <div className="setting-group">
          <label htmlFor="activation-type">تابع فعال‌سازی</label>
          <select
            id="activation-type"
            value={activation.activation}
            onChange={event =>
              onChange({
                ...activation,
                activation: event.target.value as ActivationType,
              })
            }
          >
            {Object.entries(activationLabels).map(([value, label]) => (
              <option key={value} value={value}>{label}</option>
            ))}
          </select>
        </div>

        <button type="button" className="remove-layer-button" onClick={onRemove}>
          حذف Activation
        </button>
      </div>
    )
  }

  const operation = element as NetworkOperation
  const operationType = operation.operation

  return (
    <div className="layer-settings">
      <div className="layer-settings-heading">
        <div>
          <span className="eyebrow">ویژگی‌های عملیات</span>
          <strong>{operationType.toUpperCase()}</strong>
        </div>
        <span className="status-badge">عملیات</span>
      </div>

      {(operationType === 'permute' || operationType === 'reshape') && (
        <div className="setting-group">
          <label htmlFor="operation-dimensions">ابعاد</label>
          <input
            id="operation-dimensions"
            className="number-input"
            type="text"
            inputMode="text"
            value={(operation.dimensions ?? []).join(',')}
            placeholder={operationType === 'reshape' ? 'مثلاً: ‎-1,2' : 'مثلاً: ‎0'}
            onChange={event =>
              onChange({
                ...operation,
                dimensions: parseابعاد(event.target.value, operationType),
              })
            }
          />
          <p className="protected-layer-note">
            {operationType === 'reshape'
              ? 'ابعاد را با کاما جدا کنید. استفاده از یک مقدار -1 برای استنتاج خودکار مجاز است. تعداد عناصر باید ثابت بماند.'
              : 'ترتیب ابعاد باید یک جایگشت کامل از ابعاد ورودی باشد.'}
          </p>
        </div>
      )}

      {operationType === 'flatten' && (
        <p className="protected-layer-note">
          تمام ابعاد نمونه به یک بُعد تبدیل می‌شوند؛ بُعد Batch حفظ می‌شود.
        </p>
      )}

      <button type="button" className="remove-layer-button" onClick={onRemove}>
        حذف عملیات
      </button>
    </div>
  )
}
