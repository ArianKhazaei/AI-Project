import type {
  NetworkConfig,
  PreprocessingStep,
} from './network'

export interface Dataset {
  name: string
  headers: string[]
  rows: string[][]
}

export interface DatasetSelection {
  features: string[]
  target: string
}

export interface DatasetArrayInfo {
  name: string
  shape: number[]
  dtype: string
  ndim: number
  size: number
  preview: unknown[]
}

export interface TensorDataset {
  name: string
  format: 'npy' | 'npz'
  data_type: 'tensor'
  arrays: DatasetArrayInfo[]
}

export interface DatasetBinding {
  name: string
  format: string
  input: string[]
  target: string
}

export interface PreparedDatasetInfo {
  prepared_id: string
  name: string
  task: NetworkConfig['task']
  device: string
  samples: number
  input_shape: number[]
  sample_shape?: number[]
  target_shape: number[] | null
  input_dtype: string
  target_dtype: string | null
  input_neurons: number
  output_neurons: number
  classes: number | null
  has_target: boolean
  preprocessing?: {
    steps?: PreprocessingStep[]
    [key: string]: unknown
  }
}
