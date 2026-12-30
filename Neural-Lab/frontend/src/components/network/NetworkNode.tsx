import type { Node, NodeProps } from '@xyflow/react'
import { Handle, Position } from '@xyflow/react'
import type { NetworkElement } from '../../types/network'

export const MAX_VISIBLE_NEURONS = 12

export type NetworkFlowNode = Node<
  { element: NetworkElement; index: number },
  'networkElement'
>

const activationLabels: Record<string, string> = {
  relu: 'ReLU',
  sigmoid: 'Sigmoid',
  tanh: 'Tanh',
  softmax: 'Softmax',
  gelu: 'GELU',
  leaky_relu: 'Leaky ReLU',
  none: 'None',
}

export default function NetworkNode({
  data,
  selected,
}: NodeProps<NetworkFlowNode>) {
  const { element, index } = data

  if (element.kind === 'operation') {
    return (
      <div className={`flow-special-node operation-node ${selected ? 'selected' : ''}`}>
        <Handle id="in" type="target" position={Position.Left} />
        <span className="special-node-index">{String(index + 1).padStart(2, '0')}</span>
        <strong>{element.operation.toUpperCase()}</strong>
        <small>عملیات</small>
        <Handle id="out" type="source" position={Position.Right} />
      </div>
    )
  }

  if (element.kind === 'activation') {
    return (
      <div className={`flow-special-node activation-node ${selected ? 'selected' : ''}`}>
        <Handle id="in" type="target" position={Position.Left} />
        <span className="special-node-index">{String(index + 1).padStart(2, '0')}</span>
        <strong>{activationLabels[element.activation]}</strong>
        <small>فعال‌ساز</small>
        <Handle id="out" type="source" position={Position.Right} />
      </div>
    )
  }

  const visibleCount = Math.min(element.neurons, MAX_VISIBLE_NEURONS)
  const layerClass = element.type === 'hidden' ? 'hidden-layer' : element.type

  return (
    <div className={`flow-layer-node neuron-layer ${layerClass} ${selected ? 'selected' : ''}`}>
      <Handle id="in" type="target" position={Position.Left} className="generic-handle" />
      <Handle id="out" type="source" position={Position.Right} className="generic-handle" />

      <div className="neuron-layer-heading">
        <span>{String(index + 1).padStart(2, '0')}</span>
        <strong>
          {element.type === 'input'
            ? 'Input'
            : element.type === 'output'
              ? 'Output'
              : 'Dense'}
        </strong>
        <small>{element.neurons}</small>
      </div>

      <div className="neuron-stack">
        {Array.from({ length: visibleCount }, (_, neuronIndex) => (
          <div className="neuron-row" key={`${element.id}-${neuronIndex}`}>
            <Handle
              id={`in-${neuronIndex}`}
              type="target"
              position={Position.Left}
              isConnectable={false}
            />
            <span className="neuron-dot" />
            <Handle
              id={`out-${neuronIndex}`}
              type="source"
              position={Position.Right}
              isConnectable={false}
            />
          </div>
        ))}
        {element.neurons > MAX_VISIBLE_NEURONS && (
          <span className="neuron-overflow">
            +{element.neurons - MAX_VISIBLE_NEURONS}
          </span>
        )}
      </div>
    </div>
  )
}
