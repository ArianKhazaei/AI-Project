import type { NetworkConfig } from '../../types/network'
import { calculateNetworkMetrics } from '../../utils/networkCalculations'
import { validateNetwork } from '../../utils/networkValidation'

interface Props {
  config: NetworkConfig
}

export default function NetworkAnalysis({ config }: Props) {
  const metrics = calculateNetworkMetrics(config)
  const errors = validateNetwork(config)

  const items = [
    { label: 'کل نورون‌ها', value: metrics.totalNeurons },
    { label: 'نورون‌های پنهان', value: metrics.hiddenNeurons },
    { label: 'تعداد وزن‌ها', value: metrics.weights },
    { label: 'تعداد بایاس‌ها', value: metrics.biases },
    { label: 'کل پارامترها', value: metrics.parameters },
    { label: 'اتصالات Dense', value: metrics.connections },
    { label: 'تعداد عملیات', value: metrics.operations },
    { label: 'تعداد Activations', value: metrics.activations },
  ]

  return (
    <section className="network-analysis" dir="rtl">
      <div className="analysis-heading">
        <div>
          <span className="eyebrow">تحلیل شبکه</span>
          <h3>تحلیل و محاسبات شبکه</h3>
        </div>
        <span className={`validation-status ${errors.length ? 'invalid' : 'valid'}`}>
          {errors.length ? 'معماری نامعتبر' : 'ساختار معتبر'}
        </span>
      </div>

      <div className="analysis-grid">
        {items.map(item => (
          <div className="analysis-card" key={item.label}>
            <span>{item.label}</span>
            <strong>{item.value.toLocaleString('en-US')}</strong>
          </div>
        ))}
      </div>

      <div className="validation-panel">
        <strong>اعتبارسنجی معماری</strong>
        {errors.length === 0 ? (
          <p className="validation-success">
            ترتیب گره‌ها و تنظیمات پایه معتبر هستند.
          </p>
        ) : (
          <ul className="validation-errors">
            {errors.map((error, index) => (
              <li key={index}>{error}</li>
            ))}
          </ul>
        )}
      </div>
    </section>
  )
}
