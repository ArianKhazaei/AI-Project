import type { NetworkConfig } from '../types/network'

interface Props {
  config: NetworkConfig
}

const taskLabels = {
  classification: 'طبقه‌بندی',
  regression: 'رگرسیون',
  unsupervised: 'یادگیری بدون نظارت',
}

export default function SettingsPanel({ config }: Props) {
  return (
    <aside className="settings-panel">
      <div className="panel-heading">
        <div>
          <span className="eyebrow">پیکربندی</span>
          <h2>تنظیمات شبکه</h2>
        </div>
      </div>

      <div className="setting-group">
        <label>معماری شبکه</label>
        <div className="architecture-option">
          <strong>{config.architecture}</strong>
          <span>{config.architecture === 'MLP' ? 'Multilayer Perceptron' : config.architecture}</span>
        </div>
      </div>

      <div className="setting-group">
        <label>نوع مسئله</label>
        <div className="architecture-option">
          <strong>{taskLabels[config.task]}</strong>
          <span>نوع مسئله شبکه عصبی</span>
        </div>
      </div>

      <div className="setting-group">
        <label>گره‌های شبکه</label>
        {config.layers.map((element, index) => (
          <div className="architecture-option" key={element.id}>
            <strong>
              {element.kind === 'layer'
                ? element.type === 'input'
                  ? 'Input'
                  : element.type === 'output'
                    ? 'Output'
                    : `Dense ${index}`
                : element.kind === 'operation'
                  ? element.operation.toUpperCase()
                  : element.activation.toUpperCase()}
            </strong>
            <span>
              {element.kind === 'layer' ? `${element.neurons} Neurons` : element.kind}
            </span>
          </div>
        ))}
      </div>
    </aside>
  )
}
