import './DatasetPreview.css'
import type { Dataset } from '../../types/dataset'

interface Props {
  dataset: Dataset
  features: string[]
  target: string
  onFeaturesChange: (features: string[]) => void
  onTargetChange: (target: string) => void
}

export default function DatasetPreview({
  dataset,
  features,
  target,
  onFeaturesChange,
  onTargetChange,
}: Props) {
  const missingValues = dataset.rows.reduce(
    (total, row) => total + row.filter(value => value === '').length,
    0,
  )

  const toggleFeature = (header: string) => {
    onFeaturesChange(
      features.includes(header)
        ? features.filter(item => item !== header)
        : [...features, header],
    )
  }

  return (
    <div className="dataset-details">
      <div className="dataset-stats">
        <div className="dataset-stat">
          <span>تعداد ردیف‌ها</span>
          <strong>{dataset.rows.length.toLocaleString('en-US')}</strong>
        </div>
        <div className="dataset-stat">
          <span>تعداد ستون‌ها</span>
          <strong>{dataset.headers.length}</strong>
        </div>
        <div className="dataset-stat">
          <span>مقادیر خالی</span>
          <strong className={missingValues ? 'dataset-warning' : ''}>
            {missingValues.toLocaleString('en-US')}
          </strong>
        </div>
      </div>

      <div className="dataset-section-heading">
        <h3>انتخاب ویژگی‌ها و هدف</h3>
        <span>ویژگی‌ها / هدف</span>
      </div>

      <div className="dataset-column-selection">
        {dataset.headers.map(header => (
          <label className="dataset-column-option" key={header}>
            <input
              type="checkbox"
              checked={features.includes(header)}
              onChange={() => toggleFeature(header)}
              disabled={header === target}
            />
            <span>{header}</span>
          </label>
        ))}
      </div>

      <div className="dataset-target">
        <label htmlFor="dataset-target">ستون هدف (Target)</label>
        <select
          id="dataset-target"
          value={target}
          onChange={event => {
            const nextTarget = event.target.value
            onTargetChange(nextTarget)
            onFeaturesChange(features.filter(item => item !== nextTarget))
          }}
        >
          <option value="">انتخاب ستون هدف</option>
          {dataset.headers.map(header => (
            <option key={header} value={header}>{header}</option>
          ))}
        </select>
      </div>

      <div className="dataset-section-heading">
        <h3>پیش‌نمایش داده‌ها</h3>
        <span>FIRST 10 ROWS</span>
      </div>

      <div className="dataset-table-wrapper">
        <table className="dataset-table">
          <thead>
            <tr>
              {dataset.headers.map(header => (
                <th key={header}>{header}</th>
              ))}
            </tr>
          </thead>
          <tbody>
            {dataset.rows.slice(0, 10).map((row, index) => (
              <tr key={index}>
                {row.map((value, column) => (
                  <td key={column}>
                    {value === '' ? (
                      <span className="dataset-empty">خالی</span>
                    ) : value}
                  </td>
                ))}
              </tr>
            ))}
          </tbody>
        </table>
      </div>

      <div className="dataset-selection-summary">
        <span>ویژگی‌های انتخاب‌شده: <strong>{features.length}</strong></span>
        <span>ستون هدف: <strong>{target || 'انتخاب نشده'}</strong></span>
      </div>
    </div>
  )
}

