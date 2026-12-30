import type {
  NetworkConfig,
  NetworkElement,
  NetworkLayer,
  NetworkOperation,
  NetworkActivation,
  OperationType,
  ActivationType,
  NetworkTask,
  Architecture,
} from '../../types/network'
import NetworkElementSettings from './NetworkElementSettings'

interface Props {
  config: NetworkConfig
  onChange: (config: NetworkConfig) => void
  selectedLayerId: string
  onSelectLayer: (id: string) => void
}

const activationNames: Record<ActivationType, string> = {
  relu: 'ReLU',
  sigmoid: 'Sigmoid',
  tanh: 'Tanh',
  softmax: 'Softmax',
  gelu: 'GELU',
  leaky_relu: 'Leaky ReLU',
  none: 'None',
}

function elementLabel(element: NetworkElement, index: number): string {
  if (element.kind === 'layer') {
    if (element.type === 'input') return 'Input Layer'
    if (element.type === 'output') return 'Output Layer'
    return `Dense Layer ${index}`
  }

  if (element.kind === 'operation') {
    return element.operation.toUpperCase()
  }

  return activationNames[element.activation]
}

export default function SettingsPanel({
  config,
  onChange,
  selectedLayerId,
  onSelectLayer,
}: Props) {
  const selectedElement =
    config.layers.find(element => element.id === selectedLayerId) ??
    config.layers[0]

  function insertElement(element: NetworkElement) {
    const outputIndex = config.layers.findIndex(
      item => item.kind === 'layer' && item.type === 'output',
    )

    if (outputIndex < 0) return

    const layers = [...config.layers]
    layers.splice(outputIndex, 0, element)

    onChange({ ...config, layers })
    onSelectLayer(element.id)
  }

  function createId(prefix: string) {
    let index = 1
    let id = `${prefix}-${index}`

    while (config.layers.some(element => element.id === id)) {
      index++
      id = `${prefix}-${index}`
    }

    return id
  }

  function addDense() {
const element: NetworkLayer = {
      id: createId('dense'),
      kind: 'layer',
      type: 'hidden',
      neurons: 32,
    }

    insertElement(element)
  }

  function addOperation(operation: OperationType) {
    const element: NetworkOperation = {
      id: createId(operation),
      kind: 'operation',
      operation,

      ...(operation === 'permute' ? { dimensions: [0, 2, 1] } : operation === 'reshape' ? { dimensions: [] } : {}),
    }

    insertElement(element)
  }

  function addActivation(activation: ActivationType) {
    const element: NetworkActivation = {
      id: createId(activation),
      kind: 'activation',
      activation,
    }

    insertElement(element)
  }

  function updateElement(updated: NetworkElement) {
    onChange({
      ...config,
      layers: config.layers.map(element =>
        element.id === updated.id ? updated : element,
      ),
    })
  }

  function removeElement(id: string) {
    const element = config.layers.find(item => item.id === id)
    if (!element || (element.kind === 'layer' && element.type !== 'hidden')) return

    const layers = config.layers.filter(item => item.id !== id)
    onChange({ ...config, layers })

    if (selectedLayerId === id) {
      onSelectLayer(layers[0]?.id ?? 'input')
    }
  }

  return (
    <aside className="settings-panel">
      <div className="panel-heading">
        <div>
          <span className="eyebrow">پیکربندی</span>
          <h2>تنظیمات شبکه</h2>
        </div>
      </div>

      <div className="setting-group">
        <label htmlFor="architecture">معماری شبکه</label>
        <select
          id="architecture"
          value={config.architecture}
          onChange={event =>
            onChange({ ...config, architecture: event.target.value as Architecture })
          }
        >
          <option value="MLP">MLP</option>
          <option value="CNN" disabled>CNN (به‌زودی)</option>
          <option value="RNN" disabled>RNN (به‌زودی)</option>
        </select>
      </div>

      <div className="setting-group">
        <label htmlFor="task">نوع مسئله</label>
        <select
          id="task"
          value={config.task}
          onChange={event =>
            onChange({ ...config, task: event.target.value as NetworkTask })
          }
        >
          <option value="classification">طبقه‌بندی</option>
          <option value="regression">رگرسیون</option>
          <option value="unsupervised">یادگیری بدون نظارت</option>
        </select>
      </div>

      <div className="setting-group">
        <div className="layer-list-heading">
          <label>ساختار شبکه</label>
          <span>{config.layers.length} Nodes</span>
        </div>

        <div className="layer-list">
          {config.layers.map((element, index) => (
            <button
              type="button"
              key={element.id}
              className={`layer-item ${selectedLayerId === element.id ? 'selected' : ''}`}
              onClick={() => onSelectLayer(element.id)}
            >
              <span className="layer-item-info">
                <strong>{elementLabel(element, index)}</strong>
                <span>
                  {element.kind === 'layer'
                    ? `${element.neurons} Neurons`
                    : element.kind === 'operation'
                      ? 'عملیات'
                      : 'Activation'}
                </span>
              </span>
              <span className="layer-item-indicator">
                {selectedLayerId === element.id ? '●' : '○'}
              </span>
            </button>
          ))}
        </div>
      </div>

      <div className="setting-group element-add-group">
        <label>افزودن به شبکه</label>
        <button type="button" className="add-layer-button" onClick={addDense}>
          + افزودن Dense Layer
        </button>
        <div className="element-add-grid">
          <button type="button" onClick={() => addOperation('flatten')}>تخت‌سازی</button>

          <button type="button" onClick={() => addOperation('permute')}>تغییر ترتیب ابعاد</button>
          <button type="button" onClick={() => addOperation('reshape')}>تغییر شکل</button>
        </div>
        <div className="element-add-grid">
          <button type="button" onClick={() => addActivation('relu')}>ReLU</button>
          <button type="button" onClick={() => addActivation('sigmoid')}>Sigmoid</button>
          <button type="button" onClick={() => addActivation('tanh')}>Tanh</button>
          <button type="button" onClick={() => addActivation('gelu')}>GELU</button>
          <button type="button" onClick={() => addActivation('softmax')}>Softmax</button>
          <button type="button" onClick={() => addActivation('leaky_relu')}>Leaky ReLU</button>
        </div>
      </div>

      {selectedElement && (
        <NetworkElementSettings
          key={selectedElement.id}
          element={selectedElement}
          onChange={updateElement}
          onRemove={() => removeElement(selectedElement.id)}
        />
      )}

      <p className="settings-note">
        تغییر تنظیمات، گراف شبکه را به‌صورت زنده به‌روزرسانی می‌کند.
      </p>
    </aside>
  )
}



