import type { NetworkLayer } from '../../types/network'

interface LayerSettingsProps {
  layer: NetworkLayer
  onChange: (layer: NetworkLayer) => void
  onRemove: () => void
}

export default function LayerSettings({
  layer,
  onChange,
  onRemove,
}: LayerSettingsProps) {
  const layerName = {
    input: 'Input Layer',
    hidden: 'Hidden Layer',
    output: 'Output Layer',
  }[layer.type]

  return (
    <div className="layer-settings">
      <div className="layer-settings-heading">
        <div>
          <span className="eyebrow">ویژگی‌های لایه</span>
          <strong>{layerName}</strong>
        </div>
        <span className="status-badge">{layer.type}</span>
      </div>

      <div className="setting-group">
        <label htmlFor="layer-neurons">تعداد نورون‌ها</label>
        <input
          id="layer-neurons"
          className="number-input"
          type="number"
          min={1}
          max={4096}
          step={1}
          value={layer.neurons}
          onChange={(event) => {
            const value = Number(event.target.value)

            if (Number.isInteger(value) && value >= 1 && value <= 4096) {
              onChange({ ...layer, neurons: value })
            }
          }}
        />
      </div>

      {layer.type === 'hidden' && (
        <button
          type="button"
          className="remove-layer-button"
          onClick={onRemove}
        >
          حذف این لایه
        </button>
      )}

      {layer.type !== 'hidden' && (
        <p className="protected-layer-note">
          لایه‌های ورودی و خروجی ضروری هستند و قابل حذف نیستند.
        </p>
      )}
    </div>
  )
}
