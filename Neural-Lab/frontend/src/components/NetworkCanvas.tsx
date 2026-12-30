import { useEffect, useMemo } from 'react'
import {
  ReactFlow,
  Background,
  Controls,
  MiniMap,
  useNodesState,
  useReactFlow,
  type Edge,
} from '@xyflow/react'
import '@xyflow/react/dist/style.css'
import type { NetworkConfig } from '../types/network'
import type { DatasetBinding } from '../types/dataset'
import { validateNetwork } from '../utils/networkValidation'
import NetworkNode, {
  MAX_VISIBLE_NEURONS,
  type NetworkFlowNode,
} from './network/NetworkNode'

interface Props {
  config: NetworkConfig
  selectedLayerId: string
  onSelectLayer: (id: string) => void
  onChange: (config: NetworkConfig) => void
  datasetBinding: DatasetBinding | null
}

const nodeTypes = {
  networkElement: NetworkNode,
}

function FitViewOnNodes({ nodesCount }: { nodesCount: number }) {
  const { fitView } = useReactFlow()

  useEffect(() => {
    if (!nodesCount) return
    const frame = requestAnimationFrame(() => {
      fitView({ padding: 0.2, duration: 300 })
    })
    return () => cancelAnimationFrame(frame)
  }, [nodesCount, fitView])

  return null
}

export default function NetworkCanvas({
  config,
  selectedLayerId,
  onSelectLayer,
  onChange,
  datasetBinding,
}: Props) {
  const [nodes, setNodes, onNodesChange] = useNodesState<NetworkFlowNode>([])
  const errors = validateNetwork(config)

  useEffect(() => {
    setNodes(currentNodes => {
      const previousNodes = new Map(currentNodes.map(node => [node.id, node]))
      return config.layers.map((element, index) => {
        const previous = previousNodes.get(element.id)
        return {
          id: element.id,
          type: 'networkElement',
          position: previous?.position ?? { x: index * 170, y: 170 },
          selected: element.id === selectedLayerId,
          data: { element, index },
        }
      })
    })
  }, [config.layers, selectedLayerId, setNodes])

  const edges = useMemo<Edge[]>(() => {
    const result: Edge[] = []
    for (let index = 0; index < config.layers.length - 1; index++) {
      const source = config.layers[index]
      const target = config.layers[index + 1]

      if (source.kind === 'layer' && target.kind === 'layer') {
        const sourceCount = Math.min(source.neurons, MAX_VISIBLE_NEURONS)
        const targetCount = Math.min(target.neurons, MAX_VISIBLE_NEURONS)
        for (let i = 0; i < sourceCount; i++) {
          for (let j = 0; j < targetCount; j++) {
            result.push({
              id: `${source.id}-${i}-${target.id}-${j}`,
              source: source.id,
              target: target.id,
              sourceHandle: `out-${i}`,
              targetHandle: `in-${j}`,
              type: 'straight',
              style: { stroke: '#42bfb0', strokeWidth: 0.8, opacity: 0.3 },
            })
          }
        }
      } else {
        result.push({
          id: `${source.id}-${target.id}`,
          source: source.id,
          target: target.id,
          sourceHandle: 'out',
          targetHandle: 'in',
          type: 'smoothstep',
          animated: true,
          style: { stroke: '#55d6c2', strokeWidth: 1.5 },
        })
      }
    }
    return result
  }, [config.layers])

  const totalNeurons = config.layers.reduce(
    (sum, element) => sum + (element.kind === 'layer' ? element.neurons : 0), 0,
  )

  const handleDragStop = (
    _: unknown,
    draggedNode: NetworkFlowNode,
    allNodes: NetworkFlowNode[],
  ) => {
    const draggedElement = config.layers.find(element => element.id === draggedNode.id)
    if (draggedElement?.kind === 'layer' && draggedElement.type !== 'hidden') return

    const positions = new Map(allNodes.map(node => [node.id, node.position.x]))
    const first = config.layers[0]
    const last = config.layers[config.layers.length - 1]
    if (
      first?.kind !== 'layer' || first.type !== 'input' ||
      last?.kind !== 'layer' || last.type !== 'output'
    ) return

    const middle = config.layers.slice(1, -1)
      .map((element, index) => ({
        element,
        index,
        x: positions.get(element.id) ?? index * 170,
      }))
      .sort((a, b) => a.x - b.x || a.index - b.index)
      .map(item => item.element)

    const layers = [first, ...middle, last]
    if (layers.map(item => item.id).join('|') !== config.layers.map(item => item.id).join('|')) {
      onChange({ ...config, layers })
    }
  }

  return (
    <section className="canvas-panel">
      <div className="viewer-topline">
        <div className="viewer-title">
          <div>
            <span className="eyebrow">نمایشگر مدل</span>
            <h2>بوم معماری شبکه</h2>
          </div>
        </div>
        <div className="viewer-badges">
          <span className="viewer-badge strong">{config.architecture}</span>
          <span className="viewer-badge">{totalNeurons.toLocaleString('en-US')} neurons</span>
          <span className="viewer-badge">{config.layers.length} nodes</span>
          <span className="viewer-badge">{config.task.toUpperCase()}</span>
        </div>
      </div>

      <div className="network-canvas">
        <ReactFlow
          nodes={nodes}
          edges={edges}
          nodeTypes={nodeTypes}
          onNodesChange={onNodesChange}
          onNodeClick={(_, node) => onSelectLayer(node.id)}
          onNodeDragStop={handleDragStop}
          minZoom={0.15}
          maxZoom={1.8}
          nodesDraggable
          nodesConnectable={false}
          elementsSelectable
          deleteKeyCode="Delete"
          onBeforeDelete={async ({ nodes: deletedNodes }) =>
            deletedNodes.length > 0 && deletedNodes.every(node => {
              const element = config.layers.find(item => item.id === node.id)
              return !!element && !(element.kind === 'layer' && element.type !== 'hidden')
            })
          }
          onDelete={({ nodes: deletedNodes }) => {
            const deletedIds = new Set(deletedNodes.map(node => node.id))
            const layers = config.layers.filter(element =>
              !deletedIds.has(element.id) ||
              (element.kind === 'layer' && element.type !== 'hidden'),
            )
            if (layers.length === config.layers.length) return
            onChange({ ...config, layers })
            if (deletedIds.has(selectedLayerId)) onSelectLayer(layers[0]?.id ?? '')
          }}
          proOptions={{ hideAttribution: true }}
        >
          <FitViewOnNodes nodesCount={nodes.length} />
          <Background color="#26354a" gap={22} size={1} />
          <Controls />
          <MiniMap
            pannable
            zoomable
            nodeColor={node => {
              const element = (node.data as NetworkFlowNode['data']).element
              if (element.kind === 'operation') return '#d69a53'
              if (element.kind === 'activation') return '#a88be5'
              if (element.type === 'input') return '#6c9ce7'
              if (element.type === 'output') return '#c18ce9'
              return '#40bfae'
            }}
          />
        </ReactFlow>
      </div>

      <div className="viewer-statusbar">
        <span>
          گره انتخاب‌شده: <strong>{selectedLayerId}</strong>
          {errors.length > 0 && <span style={{ color: '#f0a1a8' }}> · {errors[0]}</span>}
        </span>
        <span>
          دیتاست: <strong>{datasetBinding ? `${datasetBinding.name} · ${datasetBinding.format}` : 'متصل نشده'}</strong>
        </span>
        <span className="viewer-hints"><span>برای تغییر ترتیب، گره‌ها را بکشید</span><span>برای بزرگ‌نمایی پیمایش کنید</span></span>
      </div>
    </section>
  )
}
