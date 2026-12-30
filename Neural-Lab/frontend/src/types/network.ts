export type BlockKind = 'dense' | 'conv' | 'pool' | 'flatten' | 'activation' | 'custom'

export interface NetworkBlock {
  id: string
  kind: BlockKind
  label: string
  params: Record<string, unknown>
}

export interface ArchitectureConfig {
  name: string
  blocks: NetworkBlock[]
}

export type Architecture = 'MLP' | 'CNN' | 'RNN'
export type NetworkTask = 'classification' | 'regression' | 'unsupervised'

export type ActivationType =
  | 'relu'
  | 'sigmoid'
  | 'tanh'
  | 'softmax'
  | 'gelu'
  | 'leaky_relu'
  | 'none'

export type OperationType = 'flatten' | 'permute' | 'reshape'

export interface NetworkLayer {
  id: string
  kind: 'layer'
  type: 'input' | 'hidden' | 'output'
  neurons: number
}

export interface NetworkOperation {
  id: string
  kind: 'operation'
  operation: OperationType
  dimensions?: number[]
}

export interface NetworkActivation {
  id: string
  kind: 'activation'
  activation: ActivationType
}

export type NetworkElement =
  | NetworkLayer
  | NetworkOperation
  | NetworkActivation

export interface NormalizationStep {
  type: 'normalization'
  method: 'none' | 'min_max' | 'standardization'
  feature_range?: [number, number]
}

export interface OperationStep {
  operation: OperationType
  dimensions?: number[]
}

export type PreprocessingStep = NormalizationStep | OperationStep

export interface TrainingConfig {
  epochs: number
  batch_size: number
  learning_rate: number
  optimizer: 'adam' | 'adamw' | 'sgd' | 'rmsprop'
  loss: 'auto' | 'cross_entropy' | 'mse' | 'mae' | 'huber'
  weight_decay: number
  momentum: number
  gradient_clip: number | null
  seed: number
}

export interface NetworkGraphNode {
  id: string
  type?: string
  position: { x: number; y: number }
  data: {
    label: string
    kind: string
    params: Record<string, unknown>
    category?: string
  }
}

export interface NetworkGraphEdge {
  id: string
  source: string
  target: string
}

export interface NetworkGraph {
  nodes: NetworkGraphNode[]
  edges: NetworkGraphEdge[]
}

export interface NetworkConfig {
  architecture: Architecture
  task: NetworkTask
  layers: NetworkElement[]
  graph?: NetworkGraph
  preprocessing: {
    steps: PreprocessingStep[]
  }
  training?: TrainingConfig
}